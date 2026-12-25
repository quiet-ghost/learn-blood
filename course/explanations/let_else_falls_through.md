guide: language

What: the `else` block of a `let ... else` can reach its end and carry on.
Why: the lines after it use the names from the pattern, which have no value in the `else` case.
Look for: the end of the `else` block. It has to leave, not produce a value.

---
Wrong: the block offers "0" and then would continue.

    let .Some(v) = x else { 0 }

The block has to end by going somewhere else:
- "return" leaves the function.
- "fail" raises an error, which the function has to declare or handle.
- "break" or "continue" leaves or restarts a loop.

If what you want is a stand-in value and then to carry on, "let ... else" is the wrong
tool. For an "Option", "??" gives the stand-in. The cost: you can no longer tell a missing
value from a real one that equals the stand-in.
