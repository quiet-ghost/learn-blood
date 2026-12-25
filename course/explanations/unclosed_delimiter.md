guide: language

What: a `(`, `[` or `{` was opened and never closed.
Why: brackets show where each part of the code ends. Without the partner, Blood cannot tell.
Look for: the opening bracket at that line and column, and where its partner should be.

---
Wrong: the body of "halve" never ends, so what follows seems to be inside it.

    fn halve(n: u64) -> u64 {
        n / 2

    fn zero() -> u64 { 0 }

Right:

    fn halve(n: u64) -> u64 {
        n / 2
    }

    fn zero() -> u64 { 0 }

Usual causes:
- A "}" deleted while editing a block.
- Several brackets closing together, one short: "f(g(x)".
- A closing bracket of the wrong kind, such as "]" where ")" belongs.

The way out is to add the partner where that part really ends. Adding it at the bottom of the
file may get past this message but put code inside a block it does not belong to. Keeping
each "}" lined up with the line that opened it makes the gap easy to see.
