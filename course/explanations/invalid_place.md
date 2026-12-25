guide: language

What: the code tries to change something that cannot be changed where it is.
Why: a change needs somewhere to stay, such as a local, a field or an item of a list.
Look for: what stands on the left of `=` or `+=`. If you meant to compare, the sign is `==`.

---
A "place" is something that holds a value and can be given a new one.

Wrong: the result of a call is only a value, so nothing can be stored in it.

    assert three() = 3

Right, to compare:

    assert three() == 3

Right, to change the value: keep it in a `let` first.

    let n = three()
    n = 4

Usual causes:
- `=` typed where `==` was meant.
- Assigning to a call's result, or to a `const`, which never changes.
- Assigning to a tuple, as in `(a, b) = (b, a)`. Use `std.mem.swap(mut a, mut b)` to swap two
  places, or assign each one separately.

Ways out: use `==`, or name a local and change that. Changing a local that holds a copy does
not change where the value came from. The message may describe a rarer case; follow what it
says.
