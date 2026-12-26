# Python security

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

| Unsafe form | Safe form | Detector |
| --- | --- | --- |
| `pickle.loads(data)` on bytes from the network or a file <https://docs.python.org/3/library/pickle.html> | `json.loads(text)` for plain data, or `Model.model_validate_json(text)` at the boundary | `ruff` `suspicious-pickle-usage` (`S301`) <https://docs.astral.sh/ruff/rules/> |
| `shelve.open(path)` on a file from an untrusted source <https://docs.python.org/3/library/security_warnings.html> | `json` for plain data or a typed store such as `sqlite3`, since `shelve` is based on pickle and the security guide calls it unsuitable for untrusted sources | Manual review of every `shelve.open` call site that reads a path from outside the program |
| `tarfile.open(p).extractall(d)` with no filter <https://docs.python.org/3/library/tarfile.html> | `extractall(d, filter="data")`, the 3.14 default, and treat `AbsolutePathError` and `OutsideDestinationError` as rejections | `ruff` `tarfile-unsafe-members` (`S202`) <https://docs.astral.sh/ruff/rules/> |
| `ZipFile.extractall(d)` on an uninspected archive <https://docs.python.org/3/library/zipfile.html> | List with `namelist()`, drop absolute paths and `..` members, then extract only the allowlist | Manual review of `namelist()` output before extract <https://docs.python.org/3/library/zipfile.html> |
| `subprocess.run("cmd " + user, shell=True)` <https://docs.python.org/3/library/subprocess.html> | `subprocess.run(["cmd", user], shell=False, check=True)` with `shlex.split` only for display | `ruff` `S602`, `S603`, `S607` shell and partial-path rules <https://docs.astral.sh/ruff/rules/> |
| `xml.etree.ElementTree.fromstring(untrusted)` <https://docs.python.org/3/library/xml.html> | `defusedxml` equivalents for untrusted XML, since stdlib `xml` is flagged for entity-expansion attacks | `ruff` `S313` through `S319` xml rules <https://docs.astral.sh/ruff/rules/> |
| `hashlib.md5(pw)` or `hashlib.sha1(pw)` for passwords <https://docs.python.org/3/library/hashlib.html> | `hashlib.pbkdf2_hmac("sha256", pw, salt, 500_000)` or `hashlib.scrypt`, compare with `secrets.compare_digest` <https://docs.python.org/3/library/secrets.html> | `ruff` `S303` insecure hash and `S324` hashlib rules <https://docs.astral.sh/ruff/rules/> |
| `random.choice(alphabet)` for tokens or passwords <https://docs.python.org/3/library/secrets.html> | `secrets.token_urlsafe(32)` or `secrets.choice` for alphabet passwords | `ruff` `S311` non-cryptographic random rule <https://docs.astral.sh/ruff/rules/> |
| `tempfile.mktemp()` then open the name <https://docs.python.org/3/library/tempfile.html> | `NamedTemporaryFile(delete=False)` or `mkstemp()` plus `os.close` and `os.remove` | `ruff` `suspicious-mktemp-usage` (`S306`) <https://docs.astral.sh/ruff/rules/> |
| SQL built with f-strings such as `f"SELECT ... {name}"` <https://docs.python.org/3/library/sqlite3.html> | `cur.execute("SELECT ... WHERE name = ?", (name,))` with `?` placeholders | `ruff` `S608` SQL string-construction rule <https://docs.astral.sh/ruff/rules/> |
| `SSLContext` with `verify_mode=CERT_NONE` for an HTTPS client <https://docs.python.org/3/library/ssl.html> | `ssl.create_default_context()`, which requires certs and checks the hostname | Manual review of `verify_mode` and `check_hostname` settings |
| `logging.config.fileConfig(path)` or `dictConfig` on a configuration file from an untrusted source <https://docs.python.org/3/library/security_warnings.html> | a configuration file the project controls or a dict built in code from trusted values, since the security guide notes that logging configuration uses `eval()` | manual review of every `logging.config` call that reads a path or string from outside the program |

```python
import sqlite3


def find_user(name: str) -> list[int]:
    con = sqlite3.connect("app.db")
    rows = con.execute("SELECT id FROM users WHERE name = ?", (name,))
    return [row[0] for row in rows]
```

```python
import secrets

token = secrets.token_urlsafe(32)


def check(candidate: str) -> bool:
    return secrets.compare_digest(candidate, token)
```

## Sources

- Pickle warning and safer formats: <https://docs.python.org/3/library/pickle.html>
- Tar filters and `data` default: <https://docs.python.org/3/library/tarfile.html>
- Zip extraction note: <https://docs.python.org/3/library/zipfile.html>
- Subprocess shell warning: <https://docs.python.org/3/library/subprocess.html>
- XML entity-expansion attacks: <https://docs.python.org/3/library/xml.html>
- KDF, `usedforsecurity`, and file hashing: <https://docs.python.org/3/library/hashlib.html>
- Tokens and constant-time compare: <https://docs.python.org/3/library/secrets.html>
- `mktemp` deprecation: <https://docs.python.org/3/library/tempfile.html>
- Placeholders and SQL injection: <https://docs.python.org/3/library/sqlite3.html>
- Rule codes `S202`, `S301`, `S306`, `S311`, `S602`, `S608`: <https://docs.astral.sh/ruff/rules/>
- Client TLS defaults and hostname checks: <https://docs.python.org/3/library/ssl.html>
- `shelve` and logging configuration: <https://docs.python.org/3/library/security_warnings.html>
