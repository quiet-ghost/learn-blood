guide: language

What: the value of a `const` can't be worked out before the program runs.
Why: Blood computes it while checking the code, so it must finish and give a value.
Look for: the reason after the code's name, and the line of the `const` that is named.

---
Wrong: an unsigned number can't go below 0.

    const LOW: u64 = 5
    const GAP: u64 = LOW - 10

Right:

    const LOW: u64 = 5
    const GAP: u64 = 10 - LOW

Usual causes:
- A calculation that goes below 0 or past the largest value of its type.
- A call that loops too long, or never ends.
- Two constants that each need the other.

Ways out:
- Fix the calculation, or choose a type that holds the result.
- Work the value out in an ordinary function, when the program runs.
