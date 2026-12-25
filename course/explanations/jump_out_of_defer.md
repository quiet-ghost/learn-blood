guide: effects

What: a `return`, `break`, `continue` or `?` tries to leave a part that has to run to its end.
Why: a `defer` action, or one arm of `all` or `race`, can't decide where the function goes.
Look for: the jump the message names, and the `defer`, `errdefer`, `all` or `race` around it.

---
Wrong: the deferred action tries to choose the function's result.

    fn close_up(mut log: Vec<str>) -> u64 {
        defer { return 1 }
        log.push("work")
        2
    }

Right: the action only does its own job, and the result is given in the body.

    fn close_up(mut log: Vec<str>) -> u64 {
        defer log.push("closed")
        log.push("work")
        2
    }

A "?" on an "Option" or "Result" value counts too, since it returns early when there is
nothing inside. The arms of "all" and "race" run as tasks of their own, so a "return"
there has no function to leave.

Ways out:
- Let the part run to its end. Make decisions about leaving after it instead.
- Inside it, unpack an "Option" with "??", "match" or "if .. is" instead of "?".
- Have an arm give back a value, and act on the value afterwards.
