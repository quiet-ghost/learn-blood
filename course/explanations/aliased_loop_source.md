guide: ownership

What: a `for` loop is walking a list or other value, and the loop's body changes that value.
Why: the loop keeps its place in it. Adding or removing items would shift them under its feet.
Look for: the name after `in`, and the line in the body that changes or moves it.

---
Wrong:

    let names: Vec<str> = ["ann"]
    for x in names { names.push(x.clone()) }

Right, walking a copy while the original grows:

    for x in names.clone() { names.push(x.clone()) }

Right, using positions, with the length read before the loop starts:

    let n = names.len()
    for i in 0..n {
        let more = names[i].clone()
        names.push(more)
    }

Usual causes: adding to a list while going through it, or removing items that are no
longer wanted.

Ways out, and what each costs:
- Loop over ".clone()": simple, but copies the whole list.
- Positions: no copy of the list, but you must keep the numbers right yourself.
- Collect the changes in a second list and apply them after the loop: more memory.
- To change items where they are, write "for x in mut list".
- To drop items, "list.retain(..)" keeps the ones you choose.
