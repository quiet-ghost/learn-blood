guide: overview

What: Blood can't handle this form here, though it may look reasonable.
Why: the compiler refuses what it can't check or build, instead of guessing.
Look for: the word after `unsupported` and Blood's own sentence: they name what was refused.

---
The word after "unsupported" says what was refused. The most common one for a newcomer
is "unsupported closure": a closure that uses a local variable is stored or returned.

Wrong:

    let step: u64 = 2
    let plus = { x => x + step }

Right, handing the closure straight to the call that uses it:

    let step: u64 = 2
    let out = list.map { x => x + step }

A closure that uses nothing from outside can be stored if its type is written:

    let double: fn(u64) -> u64 = { x => x * 2 }

Two others that you may meet:
- "construct: provide": "provide" was given something that is not a layer, such as the
  name of the service itself. Name a layer of that service.
- "construct: bare_param_impl": an "impl" for every type at once, "impl<T> .. for T".
  Write it for one type at a time.

Ways out, and what each costs:
- Write the form Blood's message suggests.
- Put the work in a named "fn" and pass the values it needs as arguments: more typing
  at each call.
