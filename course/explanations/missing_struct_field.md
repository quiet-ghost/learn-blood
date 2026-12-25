guide: language

What: a value of a struct or variant is being built and one of its fields has no value.
Why: every field must hold something, and Blood does not fill in zero or empty on its own.
Look for: the field named in the message, in the declaration and in the braces that build it.

---
Wrong:

    struct Spot { x: u64, y: u64 }

    let p = Spot { x: 1 }

Right:

    let p = Spot { x: 1, y: 0 }

Usual causes:
- A field was added to the `struct` and an older line that builds it was not updated.
- A field was simply forgotten.

Ways out:
- Write the field. You choose the value each time.
- Give it a default in the declaration, `y: u64 = 0`. Then it may be left out everywhere,
  including places where you would have wanted to be reminded.
- Take the other fields from a value you already have: `Spot { x: 1, ..old }`. Fields that
  are not `Copy` are moved out of `old`.
