guide: ownership

What: a borrowed piece of a value would be kept longer than the value it points into.
Why: when the owner goes away its memory is freed, and the piece would point at nothing.
Look for: what the piece is borrowed from, and the place that returns or stores it.

---
A view does not hold text or items of its own. It points into somebody else's.
A local variable is freed at the end of its block, so no view of it can leave that block.

Wrong: the list is freed when the function ends, and the answer would point into it.

    fn leader() -> view str {
        let names: Vec<str> = ["ann", "bo"]
        names[0]
    }

Usual causes: handing back a piece of something that was made inside the function, or
putting such a piece where it lasts longer than its owner.

Ways out, and what each costs:
- Keep an owned copy (".clone()" for text, ".to_vec()" for a slice): it takes memory.
- Keep the owner, and take the piece again where you need it.
- A function may hand back a "view" of a parameter, since the caller still owns that. The
  caller's value then stays borrowed.
