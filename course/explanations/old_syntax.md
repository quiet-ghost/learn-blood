guide: language

What: the code uses a form that Blood has removed and replaced with another.
Why: it no longer has a meaning, so Blood stops and names the replacement instead of guessing.
Look for: the message. It says which word or form to drop and what to write instead.

---
The one people meet most often comes from another language:

Wrong:

    let mut total: u64 = 0
    total += 1

Right:

    let total: u64 = 0
    total += 1

`let` is enough: a local can be changed without saying `mut`. `mut` belongs on parameters,
and on the argument when you call.

Other removed forms turn up in older Blood code and examples, such as `copy struct`, which
is now written with a line above the struct:

    @derive(Copy)
    struct Spot { x: u64, y: u64 }

The way out is to write the form the message names.
