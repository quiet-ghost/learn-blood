guide: ownership

What: a value taken `mut` was left with a hole in it, or was passed on while empty.
Why: `mut` borrows a value and gives it back. The owner expects all of it to still be there.
Look for: a `move` out of a `mut` value or one of its fields, with nothing put back.

---
With "mut" you may take something out for a moment, but you must put something back
before the function ends, on every path.

Wrong: the basket is returned to the caller without its list.

    struct Basket { items: Vec<str> }
    fn take_all(move v: Vec<str>) -> u64 { v.len() }
    fn empty(mut b: Basket) -> u64 { take_all(move b.items) }

Right, leaving a fresh list behind:

    fn empty(mut b: Basket) -> u64 {
        let n = take_all(move b.items)
        b.items = []
        n
    }

Usual causes: "move" on a "mut" parameter or on a field of one, or an early "return",
"fail" or "?" between the taking and the refilling.

Ways out, and what each costs:
- Assign a new value before leaving.
- "std.mem.take(mut b.items)" takes the value and leaves an empty one in one step.
- ".clone()" instead of "move": nothing is emptied, but you copy.
- Ask for "move b: Basket" if the caller really gives the whole value up.
