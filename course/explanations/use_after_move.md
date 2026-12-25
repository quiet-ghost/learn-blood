guide: ownership

What: a value was used after it had been given away.
Why: a value has one owner. The new one may already have changed or freed it.
Look for: the line that gave it away (Blood's note), and whether that place needed to keep it.

---
Giving a value to a new owner is a move. After it, the old name is empty until you put
a new value in it. In a loop, the second round finds what the first round left behind.

Wrong: the first round gives "page" away, and the second has nothing to give.

    fn mail(move page: str) { }
    let page = "hi".clone()
    for i in 0..3 { mail(move page) }

Right, when every round can make its own:

    for i in 0..3 {
        let page = "hi".clone()
        mail(move page)
    }

Usual causes: passing it to a function that takes "move" (the word may be missing at
the call), putting it into a struct or a list, or moving it inside a loop that runs a
second time.

Ways out, and what each costs:
- Do all the reading before the move. Costs nothing.
- Give away a clone and keep the original: a second value in memory.
- Don't move it at all, if the receiver only needs to read.
- Assign the name a new value before using it again.
