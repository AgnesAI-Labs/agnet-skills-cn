# PHP versions and sources

Grounded on 2026-12-12. Rows with a later release date were checked on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| PHP | 8.6.1 (security release; 8.6.0 shipped 2026-11-19 and has critical advisories) | 2026-12-17 | security to 2030-12-31; active to 2028-12-31 | https://www.php.net/supported-versions.php, https://www.php.net/releases/8.6/en.php, https://endoflife.date/api/v1/products/php/ |
| Composer | 2.11.4 | 2026-12-09 | rolling | https://repo.packagist.org/p2/composer/composer.json, https://getcomposer.org/doc/03-cli.md |
| PHPUnit | 13.5.2 | 2026-12-08 | rolling | https://repo.packagist.org/p2/phpunit/phpunit.json, https://docs.phpunit.de/en/13.5/textui.html |
| PHPStan | 2.4.0 | 2026-12-04 | rolling | https://repo.packagist.org/p2/phpstan/phpstan.json, https://phpstan.org/user-guide/getting-started |
| `phpstan-strict-rules` | 2.1.3 | 2026-12-03 | rolling | https://repo.packagist.org/p2/phpstan/phpstan-strict-rules.json |
| PHP-CS-Fixer | 3.95.33 | 2026-12-03 | rolling | https://repo.packagist.org/p2/friendsofphp/php-cs-fixer.json, https://github.com/PHP-CS-Fixer/PHP-CS-Fixer/blob/v3.95.33/README.md |
| `PHP_CodeSniffer` | 4.0.4 | 2026-08-06 | rolling | https://repo.packagist.org/p2/squizlabs/php_codesniffer.json |
| Eris | 1.4.0 | 2026-12-07 | rolling | https://repo.packagist.org/p2/giorgiosironi/eris.json |
| `innmind/black-box` | 7.0.1 | 2026-07-03 | rolling | https://repo.packagist.org/p2/innmind/black-box.json |
| Pest | 5.4.0 (requires PHPUnit `^13.4.7`) | 2026-12-06 | rolling | https://repo.packagist.org/p2/pestphp/pest.json |
| Rector | 2.9.4 | 2026-12-07 | rolling | https://repo.packagist.org/p2/rector/rector.json, https://github.com/rectorphp/rector/blob/2.9.4/README.md |
| Monolog | 3.14.0 | 2026-12-15 | rolling | https://repo.packagist.org/p2/monolog/monolog.json |
| Guzzle | 8.8.1 | 2026-12-17 | rolling | https://repo.packagist.org/p2/guzzlehttp/guzzle.json |
| `symfony/monolog-bundle` | 4.1.0 | 2026-09-10 | rolling | https://repo.packagist.org/p2/symfony/monolog-bundle.json |

## Maintenance checks for picks

- On 2026-12-12 each pick had a non-prerelease release on packagist.
- The packagist security advisory feed (https://packagist.org/api/security-advisories/) had no 2026 advisory for `phpstan/phpstan`, `friendsofphp/php-cs-fixer`, `giorgiosironi/eris`, `monolog/monolog`, `rector/rector`, or `pestphp/pest`.
- The newest affected ranges ended below the pinned versions: `composer/composer` below 2.11.4, `phpunit/phpunit` 13.x below 13.4.4, `guzzlehttp/guzzle` 8.x below 8.8.1 (GHSA-jxpx-53gf-mvvw, high, published 2026-12-17), and `squizlabs/php_codesniffer` below 4.0.2.
- None of the pick repositories was archived on GitHub.
- Adoption evidence: packagist monthly download statistics as cited in the picks table.

## Sources

- https://www.php.net/supported-versions.php
- https://www.php.net/releases/8.6/en.php
- https://www.php.net/releases/8.5/en.php
- https://www.php.net/releases/8.4/en.php
- https://www.php.net/manual/en/migration86.incompatible.php
- https://www.php.net/manual/en/migration86.deprecated.php
- https://www.php.net/manual/en/migration85.incompatible.php
- https://www.php.net/manual/en/migration85.deprecated.php
- https://endoflife.date/api/v1/products/php/
- https://repo.packagist.org/p2/composer/composer.json
- https://repo.packagist.org/p2/phpunit/phpunit.json
- https://repo.packagist.org/p2/phpstan/phpstan.json
- https://repo.packagist.org/p2/phpstan/phpstan-strict-rules.json
- https://repo.packagist.org/p2/friendsofphp/php-cs-fixer.json
- https://repo.packagist.org/p2/giorgiosironi/eris.json
- https://repo.packagist.org/p2/monolog/monolog.json
- https://repo.packagist.org/p2/guzzlehttp/guzzle.json
- https://repo.packagist.org/p2/rector/rector.json
- https://repo.packagist.org/p2/pestphp/pest.json
- https://repo.packagist.org/p2/vimeo/psalm.json
- https://repo.packagist.org/p2/squizlabs/php_codesniffer.json
- https://repo.packagist.org/p2/innmind/black-box.json
- https://repo.packagist.org/p2/laravel/framework.json
- https://repo.packagist.org/p2/symfony/monolog-bundle.json
- https://packagist.org/packages/phpstan/phpstan/stats.json
- https://packagist.org/packages/phpunit/phpunit/stats.json
- https://packagist.org/packages/pestphp/pest/stats.json
- https://packagist.org/packages/vimeo/psalm/stats.json
- https://packagist.org/packages/friendsofphp/php-cs-fixer/stats.json
- https://packagist.org/packages/squizlabs/php_codesniffer/stats.json
- https://packagist.org/packages/giorgiosironi/eris/stats.json
- https://packagist.org/packages/innmind/black-box/stats.json
- https://packagist.org/packages/guzzlehttp/guzzle/stats.json
- https://packagist.org/packages/monolog/monolog/stats.json
- https://packagist.org/api/security-advisories/
- https://getcomposer.org/doc/03-cli.md
- https://phpstan.org/user-guide/getting-started
- https://phpstan.org/user-guide/rule-levels
- https://phpstan.org/user-guide/command-line-usage
- https://phpstan.org/config-reference
- https://docs.phpunit.de/en/13.5/textui.html
- https://github.com/sebastianbergmann/phpunit/archive/refs/tags/13.5.2.tar.gz
- https://github.com/PHP-CS-Fixer/PHP-CS-Fixer/blob/v3.95.33/README.md
- https://github.com/PHP-CS-Fixer/PHP-CS-Fixer/blob/v3.95.33/doc/config.rst
- https://github.com/PHP-CS-Fixer/PHP-CS-Fixer/blob/v3.95.33/doc/ruleSets/PER-CS.rst
- https://github.com/PHPCSStandards/PHP_CodeSniffer/archive/refs/tags/4.0.4.tar.gz
- https://www.php-fig.org/per/coding-style/
- https://github.com/rectorphp/rector/blob/2.9.4/README.md
- https://psalm.dev/docs/security_analysis/
