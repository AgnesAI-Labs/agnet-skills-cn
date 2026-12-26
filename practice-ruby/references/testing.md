# Ruby testing
Grounded on 2026-12-12.

Write each test against an observable property, not against incidental text such as `inspect` output or formatted error strings.

| Smell | Replacement | Why |
|---|---|---|
| One example input per behavior, hand-picked | A `PropCheck.forall` property over generated inputs inside the Minitest test, asserting the invariant for every case | Hand-picked inputs miss the empty array and the boundary the generator finds in seconds <https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md> |
| Reproducing a property failure by re-running the whole suite | Reproducing with a fixed seed, as in `.sample(1, size: 10, rng: Random.new(42))` | A fixed seed replays the exact sequence that failed <https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md> |
| `include PropCheck::Generators` in the test file | `G = PropCheck::Generators` and explicit `G.array`, `G.integer` calls | A local named `float` or `array` silently shadows an included generator <https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md> |
| A suite that passes alone but fails in the full run | Reproduce with a fixed seed (`SEED=n rake` or `--seed n`), then follow the isolation step in SKILL.md | Minitest randomizes test order, so shared state leaks surface only under some orders <https://raw.githubusercontent.com/minitest/minitest/master/README.rdoc> |

```ruby
require "minitest/autorun"
require "prop_check"

def ascending_unique(numbers)
  numbers.uniq.sort
end

class AscendingUniqueTest < Minitest::Test
  G = PropCheck::Generators

  def test_ascending_unique_keeps_order_and_members
    PropCheck.forall(G.array(G.integer)) do |numbers|
      result = ascending_unique(numbers)
      raise "not strictly ascending" unless result.each_cons(2).all? { |a, b| a < b }
      raise "lost a member" unless numbers.all? { |n| result.include?(n) }
      raise "added a member" unless result.all? { |n| numbers.include?(n) }
    end
  end
end
```

## Sources

- `forall`, generators, shrinking, seeded `sample`: https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md
- `--seed` and `SEED=n rake`, randomized test order: https://raw.githubusercontent.com/minitest/minitest/master/README.rdoc
- `minitest --bisect` and `-b` as the order-failure isolation tool (added in Minitest 6.0.0): https://raw.githubusercontent.com/minitest/minitest/master/History.rdoc
