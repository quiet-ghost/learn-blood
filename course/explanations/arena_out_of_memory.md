guide: traps

What: the code asked for more memory than a check may use: 2 GB.
Why: without a limit, one loop that keeps adding could fill all of your computer's memory.
Look for: a loop that adds to a "Vec", "str" or "Map": what makes it reach its exit?

---
This is usually a loop that keeps adding to a "Vec", "str" or "Map" and never reaches its
exit, so the collection grows until the limit is reached.

Wrong: "n" is never changed, so the loop adds for ever.

    let seen: Vec<u64> = []
    let n: u64 = 3
    while n > 0 {
        seen.push(n)
    }

Right:

    while n > 0 {
        seen.push(n)
        n -= 1
    }

Less often, a single request is far too large, for instance a length that came out of a
wrong calculation.

The limit is there so that such a loop can't fill the whole computer's memory. It works on
Linux. macOS has no such limit, and there the ten-second limit stops the test instead.

How to find it:
- Look at every loop that adds something: what has to change for it to stop?
- Put "dbg(seen.len())", with your own collection's name, in the loop and watch it grow.
- Careful: "blood test" run by yourself has no such limit and can fill the memory within
  seconds. Check your change with the course instead.
