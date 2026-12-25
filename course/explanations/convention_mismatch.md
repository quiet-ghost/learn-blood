guide: ownership

What: a call and the function disagree about how a value is passed: read, `mut` or `move`.
Why: a function may change or keep your value only where that is agreed, not by surprise.
Look for: the parameter in the function's signature, and the same argument at the call.

---
There are three ways to pass a value, and the call normally says the same as the signature
("move" can sometimes be left out, see below):

    fn f(x: Vec<u64>)          f(list)          the function reads it
    fn f(mut x: Vec<u64>)      f(mut list)      the function changes it
    fn f(move x: Vec<u64>)     f(move list)     the function keeps it

Wrong: the function only reads, and the call offers it for changing.

    fn size_up(x: Vec<u64>) -> u64 { x.len() }

    let n = size_up(mut list)

Right:

    let n = size_up(list)

Usual causes: "mut" or "move" missing at the call, or written there for a parameter that
does not ask for it, and handing something you were only lent to a function that keeps it.

"move" may be left out for a variable of your own or a value made on the spot. The
value is still given away.

Ways out, and what each costs:
- Make the call agree with the signature: "mut" means your value may be different after
  the call, and a "move" parameter means you can't use it afterwards.
- Give a "move" parameter a clone to keep yours, at the price of a copy.
- Change the signature only if the function really needs less, or more.
