guide: std

What: the program asked for a position that the list, slice or text does not have.
Why: reading past the end would return whatever happens to lie there in memory.
Look for: the index and the length in the message, and how the index was worked out.

---
Positions start at 0, so a list of three items has the positions 0, 1 and 2.

Wrong: "..=" includes the end, so the last round reads position 3.

    let xs: Vec<u64> = [4, 5, 6]
    let sum: u64 = 0
    for i in 0..=xs.len() { sum += xs[i] }

Right:

    for i in 0..xs.len() { sum += xs[i] }

Usual causes: "..=" where ".." was meant, assuming a list is not empty, or an index that
came from outside and was never checked.

Ways out, and what each costs:
- "for x in xs" needs no index at all.
- "xs.get_view(i)" answers ".None" past the end; you must handle that.
- "xs.get(i)" gives a copy and fails with "std.NotFound"; you handle the failure.
- "if i < xs.len()" first: clear, and you choose what else happens.
