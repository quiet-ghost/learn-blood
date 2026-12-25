guide: language

What: a `break` or `continue` can't leave from where it stands.
Why: it works only on a loop around it in the same function, and takes no borrowed piece along.
Look for: a closure between the jump and the loop, or whether there is a loop at all.

---
A block handed to a method such as "for_each" is a closure. It runs as a function of its
own, even though it looks like the body of a loop.

Wrong:

    fn before_big(xs: Vec<u64>) -> u64 {
        let n: u64 = 0
        xs.for_each { x => if x > 9 { break } else { n += 1 } }
        n
    }

Right, with a real loop:

    fn before_big(xs: Vec<u64>) -> u64 {
        let n: u64 = 0
        for x in xs {
            if x > 9 { break }
            n += 1
        }
        n
    }

Ways out:
- Use "for" when you need to stop or skip.
- In a closure, "if" around the work skips one item.
- Look for a method that stops by itself, or keep a flag that says you are done.
