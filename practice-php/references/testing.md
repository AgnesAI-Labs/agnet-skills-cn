# Testing

Grounded on 2026-12-12.

The gate commands live in `SKILL.md`. This file adds the selection, triage, property-test, and smell facts that the gate does not state. Versions follow the picks in `SKILL.md`.

## Selection and triage commands

| Task | Command | Source |
|---|---|---|
| List the tests that would run without running them | `vendor/bin/phpunit --list-tests` | <https://docs.phpunit.de/en/13.5/textui.html> |
| List test IDs for batching across parallel CI jobs | `vendor/bin/phpunit --list-test-ids > test-ids.txt` | <https://docs.phpunit.de/en/13.5/textui.html> |
| Run one batch from a file of IDs | `vendor/bin/phpunit --test-id-filter-file batch-1.txt` | <https://docs.phpunit.de/en/13.5/textui.html> |
| Run a single test by its canonical ID | `vendor/bin/phpunit --run-test-id 'App\Tests\ExampleTest::testOne'` | <https://docs.phpunit.de/en/13.5/textui.html> |
| Drop a group without editing config, or combine groups with `+` | `vendor/bin/phpunit --exclude-group network`, `vendor/bin/phpunit --group database+slow` | <https://docs.phpunit.de/en/13.5/textui.html> |
| Run only tests covering one unit | `vendor/bin/phpunit --covers App\Domain\Invoice` | <https://docs.phpunit.de/en/13.5/textui.html> |

PHPUnit separates outcome from issues: a test fails when an assertion fails and errors on an unexpected exception or PHP error. With a long list, fix the errors first, then look at the failures. <https://docs.phpunit.de/en/13.5/textui.html>

## Property testing with Eris

Eris ports QuickCheck-style testing to PHPUnit. It supports PHP 8.1 through 8.6 with PHPUnit 10 through 13. Install it with `composer require --dev giorgiosironi/eris` and run its examples with `vendor/bin/phpunit vendor/giorgiosironi/eris/examples`. <https://github.com/giorgiosironi/eris>

```php
<?php
use Eris\Generators;

function wrap_index(int $position, int $size): int
{
    return (($position % $size) + $size) % $size;
}

class WrapIndexTest extends \PHPUnit\Framework\TestCase
{
    use \Eris\TestTrait;

    public function testWrapIndexStaysInRange(): void
    {
        $this->forAll(Generators::choose(-1000, 1000))
            ->then(function (int $position): void {
                $index = wrap_index($position, 7);
                $this->assertTrue($index >= 0 && $index < 7 && ($index - $position) % 7 === 0, "$position wrapped to $index");
            });
    }
}
```

Eris draws a sample from the generator, checks the property on each value, and stops at the first failure. After a failure it shrinks the input toward the smallest value that still fails, so include the failing value in the assertion message. <https://github.com/giorgiosironi/eris>

## Test smells specific to this stack

| Smell | Why it fails here | Fix | Source |
|---|---|---|---|
| Asserting two `password_hash()` outputs are equal | A random salt is generated for each hashed password, so equal inputs give different hashes | Assert with `password_verify($pw, $hash)` instead | <https://www.php.net/manual/en/function.password-hash.php> |
| Feeding invalid JSON to `json_decode()` and asserting `null` | `null` is returned both for the JSON literal `null` and for undecodable input, so a test that asserts `null` passes for either | Call with `JSON_THROW_ON_ERROR` and assert the `JsonException` path | <https://www.php.net/manual/en/function.json-decode.php> |
| A property assertion without the failing value in the message | Eris checks a large sample of generated values per run; a bare `assertTrue` hides which input broke the property | Interpolate the input, as in `"$position wrapped to $index"` | <https://github.com/giorgiosironi/eris> |

## Sources

- Test selection, test-ID workflow, group combination, `--covers`, outcome versus issues: <https://docs.phpunit.de/en/13.5/textui.html>
- Eris compat range, install command, `TestTrait`, `forAll`, generators, shrinking: <https://github.com/giorgiosironi/eris>
- Per-password random salt: <https://www.php.net/manual/en/function.password-hash.php>
- `null` ambiguity and `JSON_THROW_ON_ERROR`: <https://www.php.net/manual/en/function.json-decode.php>
