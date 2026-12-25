guide: language

What: a call passes more or fewer values than the function or closure takes.
Why: each parameter needs a value, and an extra value would have nowhere to go.
Look for: the two counts in the message, then the parameter list of what you are calling.

---
Wrong:

    fn tiles(width: u64, height: u64) -> u64 { width * height }

    let floor = tiles(3)

Right:

    let floor = tiles(3, 4)

"Arity" means the number of parameters.

Usual causes:
- An argument forgotten, or one too many.
- A parameter added to or removed from the function, and one call not updated.
- A closure written with a different number of names than it will be given.
- With `value.method(a)`, the value before the dot is already the first parameter, so it is
  not written again inside the parentheses. The counts in the message include it.

Ways out: fix the call, or change the function. Changing the function means updating every
other call too.
