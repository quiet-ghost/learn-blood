guide: language

What: the code uses a name, and nothing by that name can be seen from that line.
Why: Blood settles what every name means before running, and it does not guess which you meant.
Look for: the name in the message, then where it is declared: spelling, block and namespace.

---
Wrong:

    fn triple(count: u64) -> u64 { cuont * 3 }

Right:

    fn triple(count: u64) -> u64 { count * 3 }

Usual causes:
- A spelling or capital letter that differs from the declaration.
- Something not written yet: a function, constant or type that is used but never declared.
- A `let` made inside `{ }` and used after the closing brace.
- A name from another namespace written short. There are no imports: write the full path,
  such as `shop.cart.total(line)`.
- A `priv` item used from somewhere that may not see it.
- `Some(x)` or `None` written bare. Write `.Some(x)` and `.None`.
- A word from another language, such as `int` or `panic`, or `Debug` in `@derive(...)`.
- A built-in type such as `u64` or `str` after `fails`, which takes an error type: a
  `struct` or an `enum`.

The way out is to fix the spelling, write the full path, declare the thing, or move the `let`
to a block that reaches both places. Making a private item `pub` also works, but then other
code can depend on it.
