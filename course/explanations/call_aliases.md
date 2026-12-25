guide: ownership

What: one call was handed two ways into the same value, and one of them can change it.
Why: the function would see its inputs change under its feet while it works.
Look for: the value that the parts of this call share, often one a closure uses from outside.

---
While something can change a value, nothing else in the same call may reach it. Two
common cases: a closure in the call uses a variable that the call also gets, or a
piece taken from a value earlier is passed together with that value as "mut".

Wrong: "first" looks into "names", and the call may change "names".

    fn note(mut list: Vec<str>, s: str) { list.push(s.clone()) }
    let names: Vec<str> = ["ann"]
    let first = names[0]
    note(mut names, first)

Right: pass a copy.

    let first = names[0].clone()
    note(mut names, first)

Wrong: the closure changes "total", and "total" is also an argument.

    fn each(mut n: u64, f: u64 -> ()) { f(1) }
    let total: u64 = 0
    each(mut total) { x => total += x }

Right: the closure changes a different variable.

    let sum: u64 = 0
    each(mut total) { x => sum += x }

Ways out, and what each costs:
- Copy what one side needs into a local before the call: an extra line, maybe a copy.
- Have the function return a result and apply it after the call.
- Split the work into two calls.
