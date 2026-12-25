guide: ownership

What: the code needs a second copy of a value whose type Blood may not copy.
Why: not every type can be duplicated, so copying has to be something the type allows.
Look for: the type being copied, and whether generic code promised that it can be.

---
The usual situations are below. A lock or an atomic counter can't be copied either.

1. A generic function copies a "T" without saying that "T" can be copied.

Wrong:

    fn twice<T>(x: T) -> Vec<T> { [x.clone(), x.clone()] }

Right, adding the promise (a bound):

    fn twice<T: std.Clone>(x: T) -> Vec<T> { [x.clone(), x.clone()] }

2. "[x; n]" fills a list with n copies of "x". It only does that for types that copy
for free.

Wrong:

    let names: [str; 3] = ["ann".clone(); 3]

Right: write the items out, or mark your own type "@derive(Copy)" if all its fields
are small plain values.

3. ".clone()" on a "linear" value. Such a value must be used up exactly once, so there
can be no second one. The message may speak of a type parameter all the same.

Ways out, and what each costs:
- A "std.Clone" bound: callers can only use types that can be cloned.
- "@derive(Copy)": only for types made of numbers, bools and other such types.
- Ask for the values with "move", so no copy is needed, but the caller gives them up.
