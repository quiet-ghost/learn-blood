guide: effects

What: a `fail` raises an error in a place that is not allowed to raise it.
Why: callers rely on the signature to know every way a piece of code can fail.
Look for: the `fail` or the closure Blood points at, and what the function around it accepts.

---
An ordinary function that forgets "fails" reports "unhandled_failure". This code is
for places where the error has nowhere to go, most often a closure handed to a
function that does not accept failing closures.

Wrong: "apply" calls "f" and has no way to receive a failure.

    struct Bad {}
    fn apply(x: u64, f: u64 -> u64) -> u64 { f(x) }
    fn run() -> u64 fails { Bad } { apply(1) { x => fail Bad {} } }

Right: the closure answers with a value, and the function decides afterwards.

    fn run() -> u64 fails { Bad } {
        let got = apply(1) { x => x }
        if got == 0 { fail Bad {} }
        got
    }

Ways out, and what each costs:
- Return an "Option" or a value from the closure and fail outside it: a few more lines.
- Use a "for" loop instead of the closure, so "fail" is in the function itself.
