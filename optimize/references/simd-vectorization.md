# SIMD vectorization

Load when a hot arithmetic loop refuses compiler auto-vectorization, when reading Clang or GCC vectorization reports, or when a candidate proposes SSE2, AVX2, FMA, or NEON intrinsics. Let the compiler vectorize first and write intrinsics where it cannot.

Every intrinsic path needs a compile-time target guard, a runtime feature check, and a scalar fallback, because the binary runs on CPUs the build machine never saw. This reference explains and drafts; edits land through the normal coding path, and nothing touches remote. The job is done when the vector path is guarded by a compile-time target and a runtime feature check, the scalar fallback exists, and the speedup is measured on the target machine.

## What you need up front

- The hot loop or kernel. Required.
- The compiler and flags. Required, because vectorization reports differ between GCC and Clang.
- The deployment CPU range. Required before choosing the ISA level.

## Ask the compiler first

1. Check whether the loop vectorizes already. Clang prints remarks with `-Rpass`, `-Rpass-missed`, and `-Rpass-analysis`; GCC prints with `-fopt-info-vec`, `-fopt-info-vec-missed`, and `-fopt-info-vec-optimized`. Move on once the loop has a verdict with the reason.

```bash
clang -O2 -march=native -Rpass-missed=loop-vectorize src.c
gcc -O2 -march=native -fopt-info-vec-missed src.c
```

2. Fix the loop before reaching for intrinsics. The usual blockers and their fixes:

| Blocker | Fix |
|---------|-----|
| Loop-carried dependency | A true recurrence (`dst[i]` uses `dst[i-1]`) stays scalar or becomes a scan for an associative operation. A reduction becomes independent partial accumulators per lane, combined at the end; for floats that reassociation changes rounding |
| Early exit or data-dependent break | Move the exit into a mask or split the loop |
| Non-contiguous memory | Gather, scatter, or restructure to stride one |
| Possible aliasing | Prove the ranges disjoint and publish that precondition before adding `__restrict`. Otherwise keep an overlap check and route overlapping calls to the plain-pointer scalar loop |
| Unknown trip count | Keep a scalar tail loop |

The sample in step 4 states the same split in code: `__restrict` appears only on `add_avx2`, reached after the overlap check passes, and overlapping calls take `add_scalar` with plain pointers.

## Dispatch on the running CPU

3. Detect CPU features at runtime before any intrinsic path runs. Move on once dispatch selects the widest ISA the running CPU supports.

```c
#include <stdbool.h>

static bool have_avx2(void) {
    return __builtin_cpu_supports("avx2") != 0;
}
```

`have_avx2` delegates detection to GCC: `__builtin_cpu_supports("avx2")` returns nonzero when the running CPU and OS support AVX2, so no manual CPUID or XCR0 read and no global `-mavx2` or `-mxsave` is needed in this baseline function. Call it from ordinary code; no ifunc resolver is needed. No FMA check belongs here: the kernel in step 4 uses no FMA, and an FMA kernel checks `__builtin_cpu_supports("fma")` separately.

## The x86 kernels

4. Write the x86 paths. SSE2 moves four floats per `__m128`; AVX2 moves eight per `__m256`. `_mm256_loadu_ps` and `_mm256_storeu_ps` accept any valid `float` address, so use them unless profiling proves aligned forms pay. Move on once the AVX2 path compiles under its target attribute, the tail handles the remainder, and dispatch routes overlapping ranges to scalar.

```c
#include <immintrin.h>
#include <stddef.h>
#include <stdint.h>

static void add_scalar(float *dst, const float *a, const float *b, size_t n) {
    for (size_t i = 0; i < n; i++)
        dst[i] = a[i] + b[i];
}

__attribute__((target("avx2")))
static void add_avx2(float *__restrict dst, const float *__restrict a,
                     const float *__restrict b, size_t n) {
    size_t i = 0;
    for (; i + 8 <= n; i += 8) {
        __m256 va = _mm256_loadu_ps(a + i);
        __m256 vb = _mm256_loadu_ps(b + i);
        _mm256_storeu_ps(dst + i, _mm256_add_ps(va, vb));
    }
    for (; i < n; i++)
        dst[i] = a[i] + b[i];
}

static bool ranges_overlap(const float *x, const float *y, size_t n) {
    uintptr_t x0 = (uintptr_t)x;
    uintptr_t y0 = (uintptr_t)y;
    uintptr_t len = (uintptr_t)n * sizeof(float);
    return x0 < y0 + len && y0 < x0 + len;
}

void add_f32(float *dst, const float *a, const float *b, size_t n) {
    if (n == 0)
        return;
    if (!ranges_overlap(dst, a, n) && !ranges_overlap(dst, b, n) &&
        !ranges_overlap(a, b, n) && have_avx2())
        add_avx2(dst, a, b, n);
    else
        add_scalar(dst, a, b, n);
}
```

The detector fence in step 3 and this fence compose one complete GCC x86-64 Linux sample when placed in that order in a single translation unit, with no global `-mavx2`. Including `<immintrin.h>` does not enable any feature. The `target("avx2")` attribute scopes AVX2 code generation to `add_avx2`, and `have_avx2` gates every call. Valid inputs are `dst`, `a`, and `b` each addressing `n` floats when `n > 0`, with `n` small enough that `n * sizeof(float)` fits `size_t`. Any pairwise overlap takes the scalar path, which also keeps in-place addition correct.

### x86 vector types

| Type | Width | Elements |
|------|-------|----------|
| `__m128`, `__m128d`, `__m128i` | 128-bit | 4 x f32, 2 x f64, integer variants |
| `__m256`, `__m256d`, `__m256i` | 256-bit | 8 x f32, 4 x f64, integer variants |
| `__m512`, `__m512d`, `__m512i` | 512-bit | 16 x f32, 8 x f64, integer variants |

### Float intrinsics, SSE2 versus AVX2

Scope note: the 128-bit column gives the vector shape. Several rows need more than SSE2, and the table names the extra feature (SSE3, SSE4.1, or FMA) per row.

| Operation | SSE2 (4 x f32) | AVX2 (8 x f32) |
|-----------|----------------|----------------|
| Load, aligned and unaligned | `_mm_load_ps`, `_mm_loadu_ps` | `_mm256_load_ps`, `_mm256_loadu_ps` |
| Store, aligned and unaligned | `_mm_store_ps`, `_mm_storeu_ps` | `_mm256_store_ps`, `_mm256_storeu_ps` |
| Add, subtract | `_mm_add_ps`, `_mm_sub_ps` | `_mm256_add_ps`, `_mm256_sub_ps` |
| Multiply, divide | `_mm_mul_ps`, `_mm_div_ps` | `_mm256_mul_ps`, `_mm256_div_ps` |
| FMA, needs FMA feature | `_mm_fmadd_ps` | `_mm256_fmadd_ps` |
| Min, max | `_mm_min_ps`, `_mm_max_ps` | `_mm256_min_ps`, `_mm256_max_ps` |
| Sqrt | `_mm_sqrt_ps` | `_mm256_sqrt_ps` |
| Broadcast, zero | `_mm_set1_ps`, `_mm_setzero_ps` | `_mm256_set1_ps`, `_mm256_setzero_ps` |
| Compare equal | `_mm_cmpeq_ps` | `_mm256_cmp_ps(v, v, _CMP_EQ_OQ)` |
| Blend, needs SSE4.1 | `_mm_blend_ps` | `_mm256_blend_ps` |
| Shuffle | `_mm_shuffle_ps` | `_mm256_shuffle_ps` |
| Horizontal add | `_mm_hadd_ps`, SSE3 | `_mm256_hadd_ps` |

### AVX2 integer intrinsics

| Operation | 32-bit integer, 8 lanes |
|-----------|-------------------------|
| Load, store (unaligned) | `_mm256_loadu_si256`, `_mm256_storeu_si256` |
| Add | `_mm256_add_epi32` |
| Multiply low | `_mm256_mullo_epi32` |
| And, or, xor | `_mm256_and_si256`, `_mm256_or_si256`, `_mm256_xor_si256` |
| Shift left or right | `_mm256_slli_epi32`, `_mm256_srli_epi32` |
| Gather | `_mm256_i32gather_epi32(base, idx, scale)` |
| Broadcast, compare equal | `_mm256_set1_epi32`, `_mm256_cmpeq_epi32` |
| Blend 32-bit lanes by immediate | `_mm256_blend_epi32` |
| Blend bytes by mask sign bits | `_mm256_blendv_epi8` |

`_mm256_blendv_epi8` selects each byte by the sign bit of the matching mask byte. For example, mask `0x80000000` repeated in each 32-bit lane sets only the top byte's sign bit, so only that byte blends in each lane; an all-ones mask sets every byte's sign bit and selects all bytes. Use `_mm256_blend_epi32` for lane granularity, or `_mm256_blendv_ps` on a float cast for sign-bit-per-float-lane selection.

FMA is separate from AVX2: `have_avx2()` never proves FMA, so an FMA kernel also needs `__builtin_cpu_supports("fma") != 0`. A per-function `target` attribute enables code generation for that function without redefining translation-unit macros such as `__FMA__`, so do not guard the intrinsic with `#if defined(__FMA__)` in a baseline translation unit, and do not guard the definition with `#ifdef __AVX2__` or dispatch names a missing function. The per-function form needs no translation-unit flag:

```c
__attribute__((target("avx2,fma")))
static void fmadd_once(float *dst, const float *a, const float *b, const float *c) {
    __m256 va = _mm256_loadu_ps(a);
    __m256 vb = _mm256_loadu_ps(b);
    __m256 vc = _mm256_loadu_ps(c);
    _mm256_storeu_ps(dst, _mm256_fmadd_ps(va, vb, vc));
}
```

Preconditions: `dst`, `a`, `b`, and `c` each address eight floats, `dst` does not partially overlap `a`, `b`, or `c`, and call only after `have_avx2()` and `__builtin_cpu_supports("fma")` both return true. No `__m256` crosses the dispatch call because only pointers pass between the baseline caller and the attributed function.

## The ARM kernel and the final choice

5. Write the NEON path for ARM. NEON is baseline on AArch64, so the 128-bit float add needs no runtime feature check there. Move on once the NEON path builds for `aarch64` and handles a count that is not a multiple of four.

```c
#include <arm_neon.h>
#include <stddef.h>

void add4_neon(float *dst, const float *a, const float *b, size_t n) {
    size_t i = 0;
    for (; i + 4 <= n; i += 4) {
        float32x4_t va = vld1q_f32(a + i);
        float32x4_t vb = vld1q_f32(b + i);
        vst1q_f32(dst + i, vaddq_f32(va, vb));
    }
    for (; i < n; i++)
        dst[i] = a[i] + b[i];
}
```

Valid inputs match the x86 contract: `dst`, `a`, and `b` each address `n` floats when `n > 0`, and `n` is an element count small enough that `i + 4` cannot wrap. The scalar tail handles remainders. This kernel requires disjoint ranges, because a shifted overlap can overwrite an input element before a later block loads it. Overlapping callers use the plain scalar loop. `vld1q_f32` and `vst1q_f32` accept any valid `float` address on AArch64.

### ARM NEON types

| Type | Elements | Width |
|------|----------|-------|
| `uint8x16_t` | 16 x u8 | 128-bit |
| `uint32x4_t`, `int32x4_t` | 4 x u32 or i32 | 128-bit |
| `float32x4_t` | 4 x f32 | 128-bit |
| `float64x2_t` | 2 x f64 | 128-bit, AArch64 |

### NEON operations

| Operation | NEON (4 x f32) |
|-----------|----------------|
| Load | `vld1q_f32` |
| Store | `vst1q_f32` |
| Add, subtract | `vaddq_f32`, `vsubq_f32` |
| Multiply | `vmulq_f32` |
| FMA | `vfmaq_f32(acc, a, b)`, computes `acc + a*b` |
| Min, max | `vminq_f32`, `vmaxq_f32` |
| Abs, sqrt | `vabsq_f32`, `vsqrtq_f32` |
| Broadcast | `vdupq_n_f32` |
| Horizontal sum | `vaddvq_f32` |

6. Decide between intrinsics and compiler builtins. Reach for intrinsics when the code needs shuffles, gathers, or horizontal reduction that auto-vectorization will not find, or when the report from step 1 names a pattern the compiler refuses. Prefer compiler auto-vectorization plus builtins like `__builtin_popcount` for element-wise arithmetic. Move on once the choice is written next to the kernel.

7. Mind alignment where it matters. `aligned_alloc(32, bytes)` requires `bytes` to be a multiple of 32 under C11, so round the allocation size up, check for null, and release it with `free`. `posix_memalign` takes the alignment as a power-of-two argument and writes through a pointer parameter instead. Alignment is mandatory for aligned forms such as `_mm256_load_ps`, which fault when misaligned. The unaligned forms used above accept any valid `float` address, but either form can have different measured performance when an access crosses a cache line or page, so aligning for performance needs measurement on the target machine. Move on once alignment claims carry the measurement that justifies them.

8. Measure on the target machine. Compare against the scalar baseline with the real data size and record the counters or timing. Move on once the speedup number exists and names the machine and build flags.

## Feature guards and dispatch

A per-function `target` attribute scopes AVX2 code generation to the attributed function and leaves the rest of a baseline translation unit unchanged, so the sample in step 4 needs no global `-mavx2`. Define the wider function unconditionally under its attribute, as `add_avx2` does in step 4, and gate the call at runtime. Dispatch is the explicit branch in `add_f32`: overlap first, then the feature check, once per call instead of per element.

## When it breaks

- Illegal instruction on an older CPU: the wider path ran without its runtime check, or the translation unit was compiled with a global `-mavx2`. Restore the dispatch and scope the flag to the function or a dedicated translation unit.
- Missing definition at build or link time: a `#ifdef __AVX2__` guard removed the definition dispatch expected, so compilation or linking fails before any unsupported instruction can execute. Define the wider function unconditionally under its attribute and gate the call at runtime.
- Fault on an aligned load or a dereferenced null allocation: `_mm256_load_ps` used on a pointer without 32-byte alignment, or an `aligned_alloc` size that was not a multiple of the alignment with the null result unchecked. Use unaligned forms, or prove alignment and round the size up.
- Auto-vectorization still refuses the loop: read the analysis remark. It names the memory dependence or the exit, so fix the named cause before writing intrinsics.
- Results differ from the scalar path: reassociation or FMA changed rounding. Compile with the intended FP contract and state it, or keep strict scalar for that kernel. One byte in each 32-bit lane changed points to `_mm256_blendv_epi8` used at lane granularity; use `_mm256_blend_epi32` there.
- NEON path fails on 32-bit ARM: AArch32 NEON types differ. Use the `aarch64` types only under `__aarch64__` and provide an AArch32 variant.
- No speedup on the target: memory bandwidth may be the wall. Measure with the cache counters before tuning the vector code further.

## What you hand back

The guarded vector kernel with its scalar fallback, the dispatch check, and the measured speedup with the build flags and machine named.

## References

- GCC x86 built-in functions (`__builtin_cpu_supports`), inspected 2026-12-18: <https://gcc.gnu.org/onlinedocs/gcc/x86-Built-in-Functions.html>
- Intel intrinsics guide: <https://www.intel.com/content/www/us/en/docs/intrinsics-guide/>
- ARM intrinsics pages: <https://developer.arm.com/architectures/instruction-sets/intrinsics/>
- Instruction timings: <https://uops.info/>
- Generated assembly: Compiler Explorer, <https://godbolt.org/>
