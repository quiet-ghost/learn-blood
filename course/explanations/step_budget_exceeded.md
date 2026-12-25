guide: perf

What: code with a limit on how much work it may do went over that limit.
Why: the budget catches work that grows too fast, or a loop that never ends.
Look for: loops and recursion in the budgeted function, and whether each moves to its end.

---
"@budget(max_steps: N)" limits how much running a function may do, counting what it
calls.

Wrong: "i" never changes.

    let i: u64 = 0
    while i < 10 { }

Right:

    while i < 10 { i += 1 }

Usual causes: a loop that does not move towards its exit, a loop inside a loop over
large data, or searching the same list again and again.

Ways out, and what each costs:
- Make every loop move towards its end.
- Stop as soon as the answer is known ("break" or "return").
- Remember results in a "Map" instead of searching again: faster, takes memory.
- Raise the budget if the work is really needed.
