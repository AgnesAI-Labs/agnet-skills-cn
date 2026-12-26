# Ruby API design and review practices
Grounded on 2026-12-12.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Model a value object as a `Struct` with writers or an `OpenStruct` | Define it with `Data.define`, which supplies value equality (`==`, `eql?`, `hash`) and `with` for derived copies | A mutable stand-in leaks aliasing bugs: two callers mutate the same object, and equality holds by accident of shared identity rather than equal content <https://docs.ruby-lang.org/en/4.0/Data.html> |
| Signal domain failures with `raise "message"` strings and catch them with a bare `rescue` | Declare `class ChargeFailed < StandardError` carrying the relevant ids, and rescue that class by name | String messages cannot be branched on, and a bare `rescue` catches `StandardError` by default, so it also swallows unrelated bugs from deeper calls <https://docs.ruby-lang.org/en/4.0/language/exceptions_md.html> |
| Silence a vendored directory with `# typed: ignore` in each file | Exclude it once with `--ignore /vendor` in `sorbet/config` | Ignored files are still read to find the sigil and never leave memory, so per-file sigils bloat every `srb tc` run <https://sorbet.org/docs/cli> |
| Guard an HTTP call with only `operation_timeout` | Add a deadline such as `request_timeout` or `read_timeout` | `operation_timeout` meters each socket operation, so a server that drips bytes can stay under it indefinitely; the deadline timeouts meter the whole request and are, per the docs, less exposed to dripping servers <https://honeyryderchuck.gitlab.io/httpx/wiki/Timeouts.html> |
| Model a sum with a hand-rolled branch that only exercises one variant | Build the input with `G.one_of` or `G.frequency`, so every arm is generated | An untested arm rots silently until production finds it <https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md> |
| Accept every `srb tc --autocorrect` suggestion in one pass | Scope the pass with `--isolate-error-code`, and re-run with `--did-you-mean=false` when names are at stake | Blanket autocorrect can apply a did-you-mean rename that changes what the program calls <https://sorbet.org/docs/cli> |

```ruby
Measure = Data.define(:amount, :unit)
m = Measure.new(2, "kg")
m.with(amount: 3)
```

```ruby
class ChargeFailed < StandardError
  attr_reader :charge_id

  def initialize(charge_id)
    @charge_id = charge_id
    super("charge #{charge_id} failed")
  end
end

begin
  raise ChargeFailed.new("ch_123")
rescue ChargeFailed => e
  puts "retry #{e.charge_id}"
end
```

```ruby
HTTPX.with(timeout: {request_timeout: 10}).get(url)
```

```ruby
require "prop_check"

def encode_id(id)
  id.to_s(36)
end

def decode_id(text)
  Integer(text, 36)
end

G = PropCheck::Generators
PropCheck.forall(G.integer) do |id|
  raise "round trip lost #{id}" unless decode_id(encode_id(id)) == id
end
```

## Sources

- `Data.define` shape, value semantics, `with`: https://docs.ruby-lang.org/en/4.0/Data.html
- Custom exception classes as `StandardError` subclasses, bare `rescue` default: https://docs.ruby-lang.org/en/4.0/language/exceptions_md.html
- `--ignore` component matching, `# typed: ignore` memory behavior, `--no-config`: https://sorbet.org/docs/cli
- Timeout kinds, `operation_timeout` per-socket semantics, deadline timeouts and dripping servers: https://honeyryderchuck.gitlab.io/httpx/wiki/Timeouts.html
- `forall`, generators, `G` alias over include, shrinking: https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md
