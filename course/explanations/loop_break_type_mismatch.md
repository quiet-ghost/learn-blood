guide: language

What: two ways out of one loop give values of different types.
Why: a loop has one result, so whichever way it ends must give the same kind of value.
Look for: every `break` in that loop, and compare the types of what they give.

---
Wrong: one exit gives text, the other a number.

    fn search(n: u64) {
        let found = loop (i: u64 = 0) {
            if i > n { break "none" }
            if i == 7 { break i }
            continue(i + 1)
        }
    }

Right: both exits give an "Option<u64>".

    fn search(n: u64) {
        let found: Option<u64> = loop (i: u64 = 0) {
            if i > n { break .None }
            if i == 7 { break .Some(i) }
            continue(i + 1)
        }
    }

Ways out:
- Give every exit the same type. "Option" suits "found it, or not".
- Use a bare "break" everywhere and keep the answer in a "let" outside the loop.
