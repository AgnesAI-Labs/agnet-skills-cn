# Security

Grounded on 2026-12-12.

Each row names the unsafe shape, the safe replacement, and the check that detects the unsafe shape. Fetch-mode and type-design facts live in `references/practices.md`; pipe and subprocess-concurrency facts live in `references/concurrency.md`.

## Hazard rows

| Unsafe form | Safe form | Detector | Source |
|---|---|---|---|
| SQL built by interpolation such as `"SELECT ... WHERE name = '$name'"` and run with `query()` | `prepare()` with a whole-value placeholder plus `execute([$in])`, as in `$stmt = $dbh->prepare("SELECT * FROM REGISTRY where name = ?"); $stmt->execute([$_GET['name']]);`, with `PDO::ATTR_ERRMODE` set to `PDO::ERRMODE_EXCEPTION` so failures throw `PDOException` instead of returning `false` | `rg -N "->query\(.*\\$" --glob '*.php' src` and `timeout 300 vendor/bin/phpstan analyse --no-progress` | <https://www.php.net/manual/en/pdo.prepared-statements.php> |
| A `LIKE` pattern written as `prepare("... LIKE '%?%'")` | Put the placeholder in place of the whole value and add the wildcards in the bound value, as in `prepare("... LIKE ?")` with `execute(["%$in%"])` | `rg -N "LIKE '%\?%'" --glob '*.php' src` | <https://www.php.net/manual/en/pdo.prepared-statements.php> |
| Raw user data printed with `echo $name` | `htmlspecialchars($name, ENT_QUOTES \| ENT_SUBSTITUTE, 'UTF-8')`, which converts `&`, `<`, `>`, and both quote types, and replaces invalid sequences instead of returning an empty string | `rg -N "echo \\$" --glob '*.php' src views` | <https://www.php.net/manual/en/function.htmlspecialchars.php> |
| A shell string built from input, such as `shell_exec("convert $path ...")` or a string `$command` passed to `proc_open()` | `proc_open([$bin, $arg], $descriptors, $pipes)`: the array form opens the process directly without going through a shell, and PHP handles argument escaping | `rg -N "shell_exec\(" --glob '*.php' src` and `rg -N "proc_open\('" --glob '*.php' src` | <https://www.php.net/manual/en/function.proc-open.php> |
| `unserialize($userInput)` on request, cache, or queue data | `json_decode($in, true, 512, JSON_THROW_ON_ERROR)` for data exchange; when legacy data must be unserialized, pass `['allowed_classes' => false]` and verify integrity with `hash_hmac()` first | `rg -N "unserialize\(" --glob '*.php' src` | <https://www.php.net/manual/en/function.unserialize.php> |
| Passwords stored with an explicit `salt` option or compared with `==` after rehashing by hand | `password_hash($pw, PASSWORD_DEFAULT)` with the generated salt, then `password_verify($pw, $hash)` and `password_needs_rehash()` on login; `password_verify()` is safe against timing attacks | `rg -N "'salt' =>" --glob '*.php' src` and `rg -N "crypt\(" --glob '*.php' src` | <https://www.php.net/manual/en/function.password-hash.php> |
| HMAC or token comparison with `$a === $b` | `hash_equals($known, $user)` with the user-supplied string as the second parameter | `rg -N "hmac" --glob '*.php' src` and review `===` comparisons nearby | <https://www.php.net/manual/en/function.hash-equals.php> |
| Session or CSRF tokens built from `mt_rand()` output | `bin2hex(random_bytes(32))`, which is suitable for long-term secrets; `random_bytes()` throws `Random\RandomException` on CSPRNG failure and `ValueError` when length is below `1` | `rg -N "rand\(" --glob '*.php' src` | <https://www.php.net/manual/en/function.random-bytes.php> |
| A new dependency added without an advisory check | `timeout 120 composer audit` before merge and a committed lock file | The `composer audit` gate in `SKILL.md` | <https://packagist.org/api/security-advisories/> |
| A file path built from `$_POST` or `$_GET` such as `unlink()` on `"$homedir/$userfile"` | Take the name through `basename()`, keep only names that match an allowlist rule, then build the path and confirm with `realpath()` that the result still starts with the base directory; `realpath()` returns `false` when the file does not exist | `rg -N "\\$_POST" --glob '*.php' src` near `unlink()`, `fopen()`, or `include` | <https://www.php.net/manual/en/security.filesystem.php> and <https://www.php.net/manual/en/function.realpath.php> |
| A file name built from user input and passed to `file_exists()`, `include`, or `fopen()`, where a NUL byte can cut the name short | Map the input through a `switch` or `match` to a fixed list of file names, as the manual's whitelisting example does | `rg -N "(include\|require\|file_exists\|fopen)\(" --glob '*.php' src` and check each argument for request data | <https://www.php.net/manual/en/security.filesystem.nullbytes.php> |
| A file saved under the client's own name, as in `move_uploaded_file($_FILES['f']['tmp_name'], 'uploads/' . $_FILES['f']['name'])` | Take the name through `basename()`, check it against an allowlist of extensions, and store the file under a generated name; never trust `full_path` or `type` | `rg -N "\['name'\]" --glob '*.php' src` near `move_uploaded_file()` | <https://www.php.net/manual/en/features.file-upload.post-method.php> |
| A state-changing form or endpoint that accepts the session cookie as its only proof of intent | A per-session token from `random_bytes()`, sent in a hidden field and compared with `hash_equals()`, with `session.cookie_samesite` set to `Lax` or `Strict` | `rg -Ni "<form" --glob '*.php' src views` and check each POST form for a hidden token field; read `session.cookie_samesite` with `ini_get()` | <https://www.php.net/manual/en/features.session.security.management.php> and <https://www.php.net/manual/en/session.security.ini.php> |
| Production code with `display_errors` on, or with `show_source()` or `highlight_file()` left in for debugging | Turn `display_errors` off, turn `log_errors` on with an `error_log` path, and remove source-printing calls before deploy | Check `php.ini` for `display_errors`, plus `rg -N "show_source" --glob '*.php' src` and `rg -N "highlight_file" --glob '*.php' src` | <https://www.php.net/manual/en/security.errors.php> |
| Session IDs accepted from URLs, or a login that keeps the pre-login session ID | Enable `session.use_strict_mode` and `session.use_only_cookies`, and call `session_regenerate_id()` when the privilege level changes | Check `php.ini` for `session.use_strict_mode`, plus `rg -N "session_regenerate_id" --glob '*.php' src` | <https://www.php.net/manual/en/features.session.security.management.php> |

## Examples

Prepared statement with error mode from the constructor:

```php
<?php
$dbh = new PDO($dsn, $user, $pw, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
$stmt = $dbh->prepare('SELECT * FROM users WHERE email = ?');
$stmt->execute([$email]);
$row = $stmt->fetch();
```

Timing-safe password check with rehash on login:

```php
<?php
if (password_verify($pw, $hash)) {
    if (password_needs_rehash($hash, PASSWORD_DEFAULT)) {
        $hash = password_hash($pw, PASSWORD_DEFAULT);
    }
}
```

## Sources

- `prepare()`, `bindParam()`, `execute()`, whole-value placeholders, `LIKE` placeholder rule, and the no-injection guarantee: <https://www.php.net/manual/en/pdo.prepared-statements.php>
- `PDO::ERRMODE_EXCEPTION` default since 8.0.0, `PDOException` with SQLSTATE, `setAttribute` form: <https://www.php.net/manual/en/pdo.error-handling.php>
- `PDO::ATTR_ERRMODE` and fetch-mode constants: <https://www.php.net/manual/en/pdo.constants.php>
- `htmlspecialchars()` default flags `ENT_QUOTES \| ENT_SUBSTITUTE \| ENT_HTML401` since 8.1.0, `ENT_IGNORE` risk note, encoding list: <https://www.php.net/manual/en/function.htmlspecialchars.php>
- `proc_open()` array command since 7.4.0 without a shell with PHP handling argument escaping: <https://www.php.net/manual/en/function.proc-open.php>
- `unserialize()` code-execution warning, `allowed_classes`, `max_depth`, `hash_hmac()` for data validation, `E_WARNING` since 8.3.0: <https://www.php.net/manual/en/function.unserialize.php>
- `json_decode()` flags and `null` return on failure: <https://www.php.net/manual/en/function.json-decode.php>
- `password_hash()` `PASSWORD_DEFAULT`, `PASSWORD_BCRYPT` cost default `12` since 8.4.0, salt option deprecated and ignored since 8.0.0, `ValueError` on bad input since 8.0.0: <https://www.php.net/manual/en/function.password-hash.php>
- `password_verify()` signature, timing safety, `crypt()` compatibility: <https://www.php.net/manual/en/function.password-verify.php>
- `hash_equals()` timing safety, second-parameter rule, length note: <https://www.php.net/manual/en/function.hash-equals.php>
- `random_bytes()` secret suitability, `Random\RandomException`, `ValueError`: <https://www.php.net/manual/en/function.random-bytes.php>
- Advisory feed behind `composer audit`: <https://packagist.org/api/security-advisories/>
- `mt_rand()` is not for cryptographic purposes or values that must stay unguessable: <https://www.php.net/manual/en/function.mt-rand.php>
- Validate file names with `basename()` and an allowlist: <https://www.php.net/manual/en/security.filesystem.php>; `realpath()` returns `false` on failure: <https://www.php.net/manual/en/function.realpath.php>
- NUL bytes in filesystem calls and the whitelisting example: <https://www.php.net/manual/en/security.filesystem.nullbytes.php>
- Upload `basename()` advice, `full_path` and `type` not to be trusted: <https://www.php.net/manual/en/features.file-upload.post-method.php>
- Sessions do not protect against CSRF; `session.cookie_samesite` `Lax` or `Strict`: <https://www.php.net/manual/en/features.session.security.management.php> and <https://www.php.net/manual/en/session.security.ini.php>
- Hide errors from users with `display_errors` off and `log_errors` on, and remove source-printing calls before deploy: <https://www.php.net/manual/en/security.errors.php>
- Reject uninitialized session IDs, keep IDs out of URLs, and regenerate on privilege change: <https://www.php.net/manual/en/features.session.security.management.php>
