guide: language

What: a `for` loop breaks with a value, but says nothing about the value when it never breaks.
Why: the loop may run to its end, or not run at all, and it would have no result to give.
Look for: the `for` around that `break`. It needs an `else` block after its body.

---
Wrong: what is the answer if no number is over 9?

    fn first_big(xs: Vec<u64>) -> u64 {
        for x in xs {
            if x > 9 { break x }
        }
    }

Right:

    fn first_big(xs: Vec<u64>) -> u64 {
        for x in xs {
            if x > 9 { break x }
        } else {
            0
        }
    }

The "else" block runs when the loop ends without a "break".

Ways out:
- Add "else" with a stand-in value. Check that it cannot be mistaken for a real result.
- Give "break .Some(x)" and "else { .None }": the caller has to handle "not found".
- If nothing uses the value, write a plain "break".
