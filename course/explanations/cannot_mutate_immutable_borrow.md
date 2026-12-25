guide: ownership

What: something tried to change a value through a name that may only read it.
Why: whoever lent the value did not agree to changes, and may be relying on it staying as is.
Look for: the name being changed, and where it comes from: a parameter, a loop or a view.

---
Some names only lend you a value: a plain parameter, the name in "for x in list", and
a view. Reading through them is fine. Changing through them is refused.

Wrong: "row" is only lent.

    fn width(row: Vec<str>) -> u64 {
        row.push("|")
        row.len()
    }

Right, changing a copy, so that the caller's list stays as it was:

    fn width(row: Vec<str>) -> u64 {
        let own = row.clone()
        own.push("|")
        own.len()
    }

If the caller's own value is meant to change, "mut" goes on the parameter and on the
argument at every call. A loop that changes the items of a list says "mut" after "in".

Usual causes: a parameter or a loop missing "mut", or passing a read-only name (a lent
parameter or a "const") on to a function that asks for "mut". Also a single "=" where a
comparison was meant: "=" changes a value and "==" compares.

Ways out, and what each costs:
- "mut": the caller's own value changes.
- A changed copy: the original stays as it was, and the copy takes more memory.
