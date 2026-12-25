guide: language

What: a `loop` with loop variables can reach the end of its body without saying what is next.
Why: the next round needs a value for each variable, and Blood will not make one up.
Look for: a path through the body that ends in neither `continue(..)` nor `break`.

---
A loop written "loop (name: Type = start)" keeps state. Every path through its body has
to choose: go again, with new values, or leave.

Wrong: when "left" is above 1, the body just ends.

    fn shrink(n: u64) -> u64 {
        loop (left: u64 = n) {
            if left <= 1 { break left }
        }
    }

Usual causes:
- The "continue(..)" at the end was forgotten.
- An "if" or "match" has a branch that does some work and then runs off the end.

Ways out:
- End every path with "continue(..)" and the values for the next round, or with "break".
- If there is nothing to carry from round to round, use a plain "loop" or a "while", which
  start again by themselves.
