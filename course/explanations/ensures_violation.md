guide: language

What: a function gave back a result that breaks its own promise.
Why: `ensures` states what every result must satisfy. A broken one means a bug in the function.
Look for: the `ensures` line, then each way the function produces its result.

---
"ensures { r => .. }" is checked when the function returns, with "r" as the result.
The blame is on the function, not on its caller.

Wrong:

    fn bigger(a: u64, b: u64) -> u64
        ensures { r => r >= a && r >= b }
    { a }

Right:

    fn bigger(a: u64, b: u64) -> u64
        ensures { r => r >= a && r >= b }
    { if a >= b { a } else { b } }

Usual causes: a forgotten branch, an edge case, or a condition that says more than the
function was meant to do.

Ways out, and what each costs:
- Fix the body for the input that broke it.
- Fix the promise if it is what is wrong. A weaker promise catches fewer bugs.
