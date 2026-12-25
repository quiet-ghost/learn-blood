guide: testing

What: a test ran for too long and was stopped before it could finish.
Why: a test that never ends tells you nothing, so there is a time limit of ten seconds.
Look for: each loop: what has to change for it to stop?

---
This is nearly always a loop that never reaches its exit.

Wrong: "n" is never changed.

    let n: u64 = 3
    while n > 0 { }

Right:

    while n > 0 { n -= 1 }

Usual causes: forgetting to change the value the condition looks at, a "continue(..)"
that passes the same values again, or waiting for input or a message that never comes.
A function that calls itself without end usually crashes instead (stack overflow).

A message that says the system stopped the test (signal 9 or 24) means that it used up its
processor time, which many busy tasks can do at once, or that the computer ran out of memory.

How to find it:
- Put "dbg(i)" inside the loop and watch whether the value moves.
- Run one test with "blood test -k NAME".
- Sometimes the code is only far too slow: look for a loop inside a loop over big data.
