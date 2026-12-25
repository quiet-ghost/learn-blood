guide: ownership

What: two arguments of one call reach the same value, and at least one can change or take it.
Why: the function treats its arguments as separate. Changing one would change the other.
Look for: a variable appearing twice in the call, where one use changes or takes it.

---
Many readers are fine. But once one argument goes to a "mut" or "move" parameter, no
other argument of that call may reach the same value.

Wrong:

    fn merge(mut into: Vec<u64>, from: Vec<u64>) { for x in from { into.push(x) } }
    let list: Vec<u64> = [1, 2]
    merge(mut list, list)        // would read the list while growing it

Right:

    let copy = list.clone()
    merge(mut list, copy)

Usual causes: passing one variable twice, or passing a struct with "mut" together with
one of its own fields.

Ways out, and what each costs:
- Copy one side into a local first: takes memory.
- Work out a small value first (a length, one field) and pass that instead.
- Write a function that takes the value once and does both jobs.
