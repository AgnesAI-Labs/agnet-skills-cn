# Zero-copy and allocation

Load when the data lens is active, or when a measured hot unit spends its time allocating, copying, cloning, or chasing pointers per element. This reference supplies shared principles for `optimize-extremely`, `optimize`, and `fastopt`; the invoking skill's benchmark protocol, behavior contract, and win rule still decide whether a change lands.

A change here is a measured candidate. Before editing, record the allocation count or bytes, cache misses, or pointer-chase cost the profile attributes to the hot unit; after editing, run the same workload, input, verifier, and measurement protocol. A change that alters aliasing, lifetime, or error behavior is reverted. For a copy removed without a measurable gain, follow the invoking skill's win rule.

## Borrowing and slicing

Pass a borrowed view to a callee that reads or mutates in place instead of requiring ownership. Rust uses `&[T]`, `&mut [T]`, and `&str`; C uses a pointer with a length, C++ uses `std::span` or `std::string_view`, and Zig uses `[]const u8` and other slices. These slice and string views typically carry a pointer plus a length (pointer plus size for `std::span` and `std::string_view`) and leave the underlying storage owned elsewhere; the view must not outlive that storage, and a borrowed type such as `Cow` may still own on another branch.

- Take `&str` or `&[T]` in a parameter when the callee does not retain the value; callers avoid a clone and can pass owned or borrowed data alike.
- Slice a container in place (`&buf[start..end]`, `span.subspan(offset, len)`, `bytes[offset..][0..len]`) instead of copying the range into a new allocation.
- Mutate an existing buffer through a mutable borrow (`&mut T`, `&mut [T]`, `&mut Vec<T>`) instead of building a replacement and swapping it.
- Use `Cow<'_, str>` or `Cow<'_, [T]>` when a function usually borrows its input and occasionally must return a changed value; the caller pays for an allocation only on the owned branch.
- Return a borrowed slice with the lifetime of its source when the caller finishes with it before the source drops. Never extend a borrow with `unsafe` transmute or a raw pointer just to avoid an owned type. A view that outlives its source is not a safe zero-copy change.
- Keep a borrowed view inside a struct only when the struct already carries the matching lifetime parameter; otherwise owned storage is simpler and safer. A child borrow must not outlive its parent or survive a mutation that invalidates it.

A reallocation of the owning collection can invalidate live borrows or views of its buffer. Finish all reads through the slice before an operation that can reallocate the owner, or restructure so the owner is not mutated while its slice is borrowed.

## Safe byte casting: bytemuck and zerocopy

Reading typed values from a byte buffer, or viewing a value as bytes, is a copy unless the language provides a checked view. Use a crate whose traits encode the validity rules instead of writing an `unsafe` cast by hand.

- `bytemuck` casts plain-old-data types. `bytes_of`, `from_bytes`, `cast_slice`, `cast_slice_mut`, and the `try_` forms view the same memory. The non-`try_` forms panic on an invalid size or alignment; the `try_` forms return `PodCastError`. Derive `Pod`, `Zeroable`, `NoUninit`, or `AnyBitPattern` as the direction requires instead of implementing the unsafe traits by hand. `Pod` types have no padding and allow any bit pattern. A slice view still requires the type's alignment, so a byte buffer at an arbitrary offset may need copying or alignment first.
- `zerocopy` derives the properties separately: `FromBytes` when any bit pattern is valid, `TryFromBytes` when some bit patterns are invalid, `IntoBytes` for viewing a value as bytes, and `Unaligned` for unaligned views. `FromBytes::ref_from_bytes`, `TryFromBytes::try_ref_from_bytes`, and `IntoBytes::write_to` return `Result`; `IntoBytes::as_bytes` is infallible and returns `&[u8]` directly. Read the padding warning in the `FromBytes` documentation before serializing a struct with padding; only non-padding bytes are guaranteed to survive a move.
- Both crates check length and alignment at the cast site and require initialized input bytes. Creating the view does not convert wire byte order for you: a zero-copy view over wire data is correct only when the wire format and host byte order agree, or the fields are interpreted and converted explicitly. Never hide a misaligned or padding-leaking view behind a reference; let the crate reject or report it.

## Arenas and bump allocation

An arena allocates many objects from one buffer and frees them together. Use it when a group of objects shares one lifetime that is shorter than the enclosing scope and the group is created and discarded per request, per batch, or per parse.

- Allocate each object from the arena (`bumpalo::Bump::alloc`, a bump `Arena`, or a single block reset between batches) instead of calling the general-purpose allocator per object. Per-object free calls disappear, and the objects sit next to each other in memory.
- Choose the reset point explicitly: `Bump::reset` or an arena reset reuses the storage for the next batch. An object allocated from the arena must not outlive the reset or the arena; the compiler or the language rules must enforce that, not a comment.
- Destructors matter. A bump allocator such as `bumpalo` does not run `Drop` for values allocated with `Bump::alloc`; use `bumpalo::boxed::Box::new_in` or `bumpalo::collections::Vec`, or drop manually, when a value owns a nested allocation or another resource. Skip the arena when objects need independent lifetimes or destructors.
- Bound the arena for long-running processes (`set_allocation_limit`, a per-batch capacity, or an explicit batch size) and measure peak memory as well as time. `Bump::set_allocation_limit` applies to new backing chunks, not to allocations within the current chunk. An arena trades individual frees for retained capacity; an unbounded batch is a memory leak with better locality.

## Inline storage: smallvec and compact_str

Inline storage avoids a heap allocation when the common case fits a small fixed capacity. Pay attention to the size of the carrier value: every copy of a struct carrying a large inline array copies that array too.

- `smallvec::SmallVec<[T; N]>` stores up to `N` elements inline and spills to the heap beyond that capacity. `spilled()` reports whether the current buffer is on the heap; `inline_size()` reports the inline capacity. Choose `N` from the measured element-count distribution; a capacity larger than the common case bloats every `SmallVec` value and its moves.
- `arrayvec::ArrayVec<T, N>` has a fixed capacity and never spills. `push` panics when full and `try_push` returns `CapacityError`. Use it when exceeding `N` is impossible or explicitly handled, not as a drop-in for an unbounded vector.
- `compact_str::CompactString` stores short strings inline and allocates only when the text exceeds the inline capacity. `is_heap_allocated()` reports which branch holds the value, `new` and `from` convert `&str` and `String`, and `from_string_buffer` converts a `String` without eagerly inlining and freeing its existing buffer. Check the crate's documentation for the inline capacity on the target width before relying on it.
- Keep inline containers out of APIs where their size or type would change the public contract unless that representation change is authorized. A `SmallVec` or `CompactString` at a boundary is a visible type change, not only an internal allocation removal.

## Structure of arrays versus array of structures

Array of structures (AoS) stores every field of one record together; structure of arrays (SoA) stores one contiguous array per field. Pick the layout from the access pattern the hot path actually has.

- AoS suits traversal that reads most fields of each record in order: one cache line brings the whole record and the next record is contiguous.
- SoA suits passes that read one or a few fields across many records: each cache line carries only the field in use, so the pass touches fewer bytes, and the compiler can vectorize across the contiguous field array. SoA also pairs with SIMD; see `simd-vectorization.md`.
- Split cold fields out of a hot struct (hot/cold splitting) when the hot path reads only a subset of fields; leave the cold data beside a pointer or in a side table. Reorder fields to reduce padding only when profiling shows the struct size or cache lines matter, and check the layout with `sizeof`, `offsetof`, or the language equivalent.
- Packed or unaligned representations reduce size but may turn loads into unaligned accesses or copies. Measure both layouts on the real input size; SoA changes indexing and public shape, so it needs the boundary decision and readability cost recorded like any other layout change.

## Buffer reuse

Reuse an allocation across iterations instead of allocating and freeing a buffer per item, when the values are consumed before the next iteration starts.

- Reserve once from a measured upper bound or a high percentile (Rust `reserve`, `reserve_exact`, and `with_capacity`; Zig `ensureTotalCapacity`) and then reset the length between uses through the language's retaining-capacity operation (Rust `clear()` or `truncate(0)`). Rust `clear` keeps the capacity; dropping and rebuilding loses it.
- Overwrite every element before reading it, track the written length explicitly, and do not expose stale tail bytes after a shrink. `set_len` and manual length changes are `unsafe` in Rust and easy to get wrong; prefer safe `extend_from_slice`, `copy_from_slice`, and iterators.
- Do not reuse a mutable buffer while a borrow of its old contents is still alive. Take ownership back only after those views end, or use two buffers and swap.
- A retained buffer lives as long as its owner. Cap retained capacity in a long-running process (shrink above a threshold or keep the pool bounded); otherwise one large request pins memory forever.
- Pools and custom allocators are a larger commitment than reusing one local buffer. Reach for them only when allocation cost remains after per-call reuse, and keep the general-purpose allocator as the scalar path.

## Measure the win and guard the contract

- Measure the cost that should move: allocation calls and bytes, peak RSS, cache misses, or pointer-chase cycles, plus the end-to-end workload time under the invoking skill's protocol. Compare before and after on the same machine and inputs.
- Prove that aliasing, borrow lifetimes, ordering, error paths, and boundary inputs are unchanged. A zero-copy view that changes validity rules or lets a caller observe bytes after a free fails the behavior gate.
- Check the tail and the cold path: an empty buffer, a non-aligned offset, a buffer longer than the inline capacity, and an input that spills the arena or `SmallVec`. The new path needs the scalar path's results on all of them.
- Revert a layout or lifetime change whose readability cost is not justified by the measured gain. Also revert one whose win sits inside measurement noise, unless the invoking skill's win rule keeps it.

## Sources
All sources below were opened and checked on 2026-12-18.

- `bytemuck` casts and traits: <https://docs.rs/bytemuck/latest/bytemuck/>
- `zerocopy` `FromBytes`: <https://docs.rs/zerocopy/latest/zerocopy/trait.FromBytes.html>
- `zerocopy` `IntoBytes`: <https://docs.rs/zerocopy/latest/zerocopy/trait.IntoBytes.html>
- `smallvec::SmallVec`: <https://docs.rs/smallvec/latest/smallvec/struct.SmallVec.html>
- `arrayvec::ArrayVec`: <https://docs.rs/arrayvec/latest/arrayvec/struct.ArrayVec.html>
- `compact_str::CompactString`: <https://docs.rs/compact_str/latest/compact_str/struct.CompactString.html>
- `bumpalo::Bump`: <https://docs.rs/bumpalo/latest/bumpalo/struct.Bump.html>
- `std::borrow::Cow`: <https://doc.rust-lang.org/std/borrow/enum.Cow.html>
