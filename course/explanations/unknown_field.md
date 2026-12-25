guide: language

What: the code names a field or enum variant that the type does not have.
Why: a type has exactly what its declaration lists, so there is nothing to read or write.
Look for: the name after the dot, then the `struct` or `enum` declaration of that value.

---
Wrong:

    struct Spot { x: u64, y: u64 }

    fn height(p: Spot) -> u64 { p.height }

Right:

    fn height(p: Spot) -> u64 { p.y }

Usual causes:
- A misspelled field or variant.
- A method written without its `()`. `p.total` asks for a field, `p.total()` calls a method.
- The value is not the type you think. An `Option<Spot>` has no `x`: take the spot out
  first, with `match` or `if p is .Some(spot)`.

Ways out:
- Use a name the declaration has.
- Add the field to the `struct`. Every place that builds it then needs a value for the new
  field, unless you give it a default.
- Add the variant to the `enum`. Every `match` on it without `_` then needs an arm.
