# Practices

Grounded on 2026-12-12.

This file loads only when the task reviews existing code or designs a public API. Each row pairs a shape found in review with the replacement and the failure the shape causes. Everyday coding rules live in `SKILL.md` and are not repeated here.

## Type and API review checklist

| Bad practice | Best practice | Failure the bad form causes | Source |
|---|---|---|---|
| A caller file with no `declare(strict_types=1)` calling typed functions | Put `declare(strict_types=1);` in each file that makes the calls, since the directive governs calls made from within its own file and not the file where the function is declared | Calls from a weak-mode file coerce `"1"` to `1` even when the target function file is strict, so wrong data passes silently | <https://www.php.net/manual/en/language.types.declarations.php> |
| A public function with no parameter or return types | Declare both, using `?T` for nullable, union types, and standalone `null` or `false` where the contract needs them | Untyped callables accept anything and fail far from the cause with `TypeError` | <https://www.php.net/manual/en/language.types.declarations.php> |
| Status codes kept as bare `string` values checked with `in_array` | Model the set as a backed enum such as `enum Status: string` and parse input with `Status::tryFrom($in)` for untrusted data or `Status::from($in)` for trusted data | A mistyped string passes validation; `from()` throws `ValueError` on unknown backing values and `tryFrom()` returns `null`, which forces the caller to handle rejection | <https://www.php.net/manual/en/language.enumerations.backed.php> |
| A `switch` block that maps values with loose comparison and fallthrough | Use a `match` expression with strict `===` arms, a return value, and a `default` arm | Loose `==` arms match unexpected types; a `match` without a covering arm throws `UnhandledMatchError` with message `Unhandled match case 5`, which exposes the missing case instead of silently falling through | <https://www.php.net/manual/en/control-structures.match.php> |
| A `new PDO($dsn)` connection with `PDO::ATTR_STRINGIFY_FETCHES` turned on, which turns every non-null fetched value into a string | Set `PDO::ATTR_DEFAULT_FETCH_MODE` to `PDO::FETCH_ASSOC` and leave `PDO::ATTR_STRINGIFY_FETCHES` off | Integer columns arrive as strings, so strict `===` checks and numeric APIs downstream fail | <https://www.php.net/manual/en/pdo.constants.php> |

## Examples

Strict header plus typed signature:

```php
<?php
declare(strict_types=1);

function add(int $a, int $b): int
{
    return $a + $b;
}

$total = add('1', 2); // TypeError: the directive in this file governs this call
```

Backed enum with explicit rejection:

```php
<?php
enum Status: string
{
    case Active = 'active';
    case Closed = 'closed';
}

$status = Status::tryFrom($input);
if ($status === null) {
    throw new ValueError('Unknown status: ' . $input);
}
```

Exhaustive match with a default arm:

```php
<?php
$result = match ($food) {
    'apple' => 'fruit',
    'carrot' => 'vegetable',
    default => 'unknown',
};
```

## Sources

- `strict_types` is a `declare` directive, and it governs calls made from within its own file: <https://www.php.net/manual/en/control-structures.declare.php> and <https://www.php.net/manual/en/language.types.declarations.php>
- `TypeError` on call, `?T` and `T|null` identity, scalar alias warning: <https://www.php.net/manual/en/language.types.declarations.php>
- Backed enum syntax, `int` or `string` backing, `from()` throwing `ValueError`, `tryFrom()` returning `null`, strict-mode `TypeError`: <https://www.php.net/manual/en/language.enumerations.backed.php>
- `match` strict `===`, return value, no fallthrough, exhaustive, `UnhandledMatchError`: <https://www.php.net/manual/en/control-structures.match.php>
- `PDO::ATTR_DEFAULT_FETCH_MODE`, `PDO::FETCH_ASSOC`, `PDO::ATTR_STRINGIFY_FETCHES`: <https://www.php.net/manual/en/pdo.constants.php>
