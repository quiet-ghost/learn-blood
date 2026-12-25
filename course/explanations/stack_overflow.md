guide: traps

What: functions called one another so deeply that the program ran out of stack.
Why: each call that has not returned yet takes some of the stack, and the stack is limited.
Look for: a function that calls itself (or two that call each other), and what stops it.

---
This is usually recursion that never reaches its end.

Wrong: nothing stops it. When "n" is 0, "n / 2" is 0 again, and the calls go on.

    fn halvings(n: u64) -> u64 { 1 + halvings(n / 2) }

Right, with a stopping case that makes no further call:

    fn halvings(n: u64) -> u64 {
        if n == 0 { return 0 }
        1 + halvings(n / 2)
    }

Blood makes no promise to turn a tail call into a loop, so a call written last in a function
can still run out of stack. A "loop" that keeps its state in loop variables does not grow
the stack: use one when the number of rounds can be large.

Usual causes: no stopping case, a stopping case the arguments never reach, a call that
passes the same value again, or correct recursion over input that is very deep.

Ways out, and what each costs:
- Add or fix the stopping case, and check that every call gets closer to it.
- Rewrite it as a loop: the stack stays flat.
- For branching data such as a tree, keep the work still to do in a "Vec": it takes memory,
  but not stack.
