guide: perf

What: code with a limit on copied data made more copies than allowed.
Why: an easy copy of a list or text goes unnoticed, and gets slow as the data grows.
Look for: `.clone()`, `get` and other copies inside the budgeted function and what it calls.

---
"@budget(max_buffer_copies: N)" limits how many times a function, with everything it
calls, may copy the contents of a buffer (the memory behind a list or text).

Wrong: comparing needs no copy.

    @budget(max_buffer_copies: 0)
    fn matches(a: Vec<u64>, b: Vec<u64>) -> bool { a.clone() == b }

Right:

    @budget(max_buffer_copies: 0)
    fn matches(a: Vec<u64>, b: Vec<u64>) -> bool { a == b }

Ways out, and what each costs:
- Borrow: a view or a slice. The original can't change while you look.
- Hand the value over with "move": no copy, but you give it up.
- Change it in place with "mut": the caller sees the change.
- Raise the budget if the copy is really wanted.
