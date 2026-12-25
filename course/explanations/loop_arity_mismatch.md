guide: language

What: `continue(..)` passes a different number of values than the loop keeps.
Why: `continue(..)` sets every loop variable for the next round, so the counts must agree.
Look for: the list in `loop (..)` and the list in `continue(..)`. Count both.

---
Wrong: the loop keeps one value and "continue" passes two.

    fn countdown(from: u64) {
        loop (left: u64 = from) {
            if left == 0 { break }
            continue(left - 1, left)
        }
    }

The values are taken in the order the loop lists its variables. A variable that does not
change is still passed on, as itself.

Usual causes:
- A variable added to the loop, or removed from it, and not every "continue" updated.
- "continue(..)" with values inside a "for" or "while", which keep no loop values. A plain
  "continue" is what you want there.

Ways out: pass one value for each loop variable, in order, or keep a value in a "let"
outside the loop and change it inside.
