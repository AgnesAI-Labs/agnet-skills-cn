# Ruby security
Grounded on 2026-12-12.

| Unsafe form | Safe form | Tool or flag that detects it |
|---|---|---|
| `Sequel.lit("balance > #{params[:min]}")`, first argument built from input | `Sequel.lit("balance > ?", params[:min].to_s)`, input only in placeholders | Review every `Sequel.lit(` call whose first argument interpolates; placeholders escape the value <https://sequel.jeremyevans.net/doc/security.html> |
| `DB[:t].lock_style(params[:mode])` or `record.lock!(params[:mode])` with user input | Pass a fixed symbol from an allowlist, never the raw parameter | Audit `lock_style` and `lock!` call sites for non-literal arguments <https://sequel.jeremyevans.net/doc/security.html> |
| `Sequel.cast(:a, params[:type])`, `Sequel.function(params[:fn])`, or `extract(params[:field])` with user input | Map the parameter through an allowlist to a literal type, function, or field name | Audit `cast`, `function`, and `extract` arguments; type and function names are used verbatim <https://sequel.jeremyevans.net/doc/security.html> |
| `DB[:t].where("name > #{x}")` under the `auto_literal_strings` extension | Do not load the extension; write `DB[:t].where(Sequel.lit("name > ?", x))` | Removing the extension turns plain strings back into escaped values instead of raw SQL <https://sequel.jeremyevans.net/doc/security.html> |
| `Album.new(params[:album])`, `record.set(params[:album])`, or `record.update(params[:album])` with a raw user hash | `record.set_fields(params[:album], [:title, :body])` or `record.update_fields(params[:album], [:title, :body])`, which ignore every key outside the trusted field list | Review model calls for user hashes; `set_fields` and `update_fields` take the untrusted hash plus a trusted field array <https://sequel.jeremyevans.net/doc/security.html> |
| `Marshal.load(user_bytes)` or `Marshal.restore(user_bytes)` | Parse with `JSON`, which loads only primitive types, then validate the result against a `dry-validation` contract | Grep for `Marshal.load` and `Marshal.restore`; untrusted bytes in either can lead to remote code execution <https://docs.ruby-lang.org/en/4.0/Marshal.html> |
| `YAML.load(user_text)` or `Psych.load` on request, file, or network data | `JSON.parse(user_text)`; the Ruby security guide says to not use YAML to deserialize untrusted data, because `YAML.load` can build arbitrary Ruby objects such as `ERB` | Grep `YAML.load`, `Psych.load`, and `YAML.unsafe_load` near input sources <https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html> |
| `eval(params[:expr])` or `eval` of any string built from input | `OPERATIONS.fetch(params[:op]).call(params[:value])` with `OPERATIONS` a fixed hash of lambdas; the guide says never pass untrusted or user-controlled input to `eval` | Grep `eval(` whose argument is not a literal <https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html> |
| `object.send(params[:name])` or `object.public_send(params[:name])` with a user-chosen method name | `ALLOWED.fetch(params[:name])` to a fixed method name, then call that; the guide says `public_send` is also dangerous with input | Grep `send(` and `public_send(` whose first argument is not a literal <https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html> |
| `Regexp.new(params[:q])` or a regex literal with `#{params[:q]}` in it | `Regexp.new(Regexp.escape(params[:q]))`, or a literal-string method such as `String#include?` | Grep `Regexp.new(` and regex literals containing `#{`; the guide says untrusted input as a pattern is generally not recommended <https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html> |
| `system("convert #{input}")`, backticks, `%x[]`, or `exec`/`spawn` with one interpolated string | `system("convert", input)`, one argument per parameter, so no shell interprets the input | Grep for backticks, `%x(`, and single-string `system`/`exec`/`spawn` calls <https://docs.ruby-lang.org/en/4.0/security/command_injection_rdoc.html> |

```ruby
DB[:accounts].where(Sequel.lit("balance > ?", params[:min].to_s))
```

```ruby
require "json"

data = JSON.parse(user_bytes)
contract.call(data)
```

```ruby
OPERATIONS = {
  "double" => ->(value) { value * 2 },
  "negate" => ->(value) { -value }
}.freeze

OPERATIONS.fetch(params[:op]).call(Integer(params[:value]))
```

```ruby
system("convert", input_path, output_path)
```

## Sources

- Literal strings, placeholders, `lock_style`, type and function names, `auto_literal_strings`, mass assignment: https://sequel.jeremyevans.net/doc/security.html
- `Marshal.load` remote code execution warning, `JSON` for untrusted data: https://docs.ruby-lang.org/en/4.0/Marshal.html
- YAML untrusted data, `eval` with user input, `send` and `public_send` with user input, `Regexp.new` with user input: https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html
- `Kernel.exec`, `Kernel.spawn`, `Kernel.system`, backticks, `%x`, `IO.popen`: https://docs.ruby-lang.org/en/4.0/security/command_injection_rdoc.html
