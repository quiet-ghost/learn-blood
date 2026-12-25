guide: language

What: an operator such as `+`, `<` or `!` is used on values it does not work with.
Why: each operator has a meaning for certain types only, and Blood will not invent one.
Look for: the operator, the types on its sides, and any method the message suggests.

---
Wrong: "!" turns true into false, and a number is neither.

    fn idle(jobs: u64) -> bool { !jobs }

Right:

    fn idle(jobs: u64) -> bool { jobs == 0 }

Usual causes:
- "!" on a number.
- "+" on text. Text is joined in other ways.
- "<" or ">" on your own type, which has no order until it has "std.Ord".
- Dividing by a written zero.
- "is" used to compare two values. "is" asks which shape a value has; use "==" to compare.

Ways out:
- Use what the message names.
- Convert one side first, or compare the fields that matter.
- For your own type, "@derive(std.Eq, std.Ord)" gives an order: field by field, in the
  order written. Check that this is the order you want.
