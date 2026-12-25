guide: language

What: a `loop` has no way out: no `break` or `return` is ever reached from it.
Why: it could never finish, and Blood cannot tell what type of value it would give.
Look for: the condition that should stop the loop. It is missing, or never leads to an exit.

---
Wrong:

    let ticks: u64 = 0
    loop {
        ticks += 1
    }

"break value" ends a loop and makes "value" the result of the whole loop. "return" leaves
the function. Writing a type on the loop or the "let" does not help: there has to be an exit.

Ways out:
- Add a condition that reaches a "break" or "return".
- Use "for" over a range when you know how many rounds there are. It stops by itself.
- Use "while" when a condition decides. It does not produce a value.
