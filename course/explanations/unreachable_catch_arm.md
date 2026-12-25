guide: effects

What: a `catch` has an arm for a failure that can never arrive there.
Why: such an arm is dead code, and usually means the error is not the one you think it is.
Look for: which failures the `try` block can really raise, and the order of the arms.

---
"catch" is checked against what the "try" block can raise. An arm that could never run
is refused.

Wrong: nothing in the block raises "Full".

    struct Empty {}
    struct Full {}
    fn take(n: u64) -> u64 fails { Empty } {
        if n == 0 { fail Empty {} }
        n
    }
    fn run() -> u64 {
        try { take(1)? } catch { Empty {} => 0, Full {} => 1 }
    }

Right:

        try { take(1)? } catch { Empty {} => 0 }

Usual causes: naming the wrong error type, an arm after a catch-all ("e" or "_"), a
"_ => ?" when nothing is left to pass on, or a "try" whose block can't fail at all.

Ways out, and what each costs:
- Delete the arm. Nothing is lost, since it could not run.
- Check the "fails { .. }" of each call in the block and name those types.
- Move a catch-all to the last place.
