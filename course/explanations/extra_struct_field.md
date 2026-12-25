guide: language

What: the braces that build a struct name a field that the struct does not have.
Why: there is no place in the struct to put the value.
Look for: the field at that line and column, then the `struct` declaration.

---
Wrong:

    struct Spot { x: u64, y: u64 }

    let p = Spot { x: 1, y: 2, z: 3 }

Right:

    let p = Spot { x: 1, y: 2 }

Usual causes:
- A misspelled field name.
- A field removed or renamed in the `struct`, but still written where it is built.
- The wrong struct name before the braces.

Ways out:
- Delete or rename what you wrote.
- Add the field to the `struct`, if the value really belongs there. Every other place that
  builds it then needs that field too, unless it has a default.
