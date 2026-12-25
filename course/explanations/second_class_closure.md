guide: language

What: a closure, or a function taken as a parameter, is used where it can't go.
Why: a closure can use local variables, so it must not outlive the call it was handed to.
Look for: the parameter written `A -> B`, and where it is stored, returned or passed on.

---
A parameter written "f: u64 -> u64" may be called, or passed on to another such
parameter. It can't be kept, because it may use variables that are about to vanish.

Wrong:

    struct Step { f: fn(u64) -> u64 }
    fn save_step(f: u64 -> u64) -> Step { Step { f } }

Right, asking for a plain function type:

    fn save_step(f: fn(u64) -> u64) -> Step { Step { f } }

The same code is used for a named function that has "needs", "fails" or "requires"
where the place can't accept those.

Ways out, and what each costs:
- For a named function with "requires": pass "{ x => name(x) }" in its place.
- "fn(T) -> R": can be stored, but callers may only pass functions and closures that
  use nothing from outside.
- Keep the closure parameter and call it now, storing its result instead.
- Store data (a number, an enum) that says what to do, and pick the code later.
