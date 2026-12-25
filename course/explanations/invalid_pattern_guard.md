guide: language

What: the `if` condition on a `match` or `catch` arm does more than look at values.
Why: a condition can be false, and then a later arm runs. It must leave nothing changed.
Look for: the code between `if` and `=>`: an assignment, a `mut` or `move`, or a call.

---
A guard is the `if` part of an arm. It only decides whether the arm is taken.

Wrong: asking the question also changes `tries`.

    match x {
        .Some(v) if record(mut tries) => v,
        _ => 0,
    }

Right: keep the guard to a question, and make the change inside the arm.

    match x {
        .Some(v) if v > 0 => {
            record(mut tries)
            v
        }
        _ => 0,
    }

A guard may not assign, change something through `mut`, `move` a value, `fail`, `defer`, or
call a function that has `needs`.

Ways out: move the work into the arm, or do it before the `match` and keep the answer in a
`let`. Doing it before means it runs every time, not only for that arm.
