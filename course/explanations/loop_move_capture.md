guide: ownership

What: a closure that may run more than once gives away a value from outside it.
Why: after the first run the value would be gone, and the next run would have nothing.
Look for: the `move` inside the closure, or the call there that keeps its argument.

---
Wrong: "for_each" runs the block once for every item.

    fn file(move note: str) { }

    let note = "hi".clone()
    [1u64, 2].for_each { n => file(move note) }

Right, giving away a clone each time:

    [1u64, 2].for_each { n => file(note.clone()) }

Ways out, and what each costs:
- Give a clone: one more value in memory for every run.
- If the receiver only needs to read, have it borrow the value instead of taking it.
- Make the value inside the closure, so each run has its own.
