guide: traps

What: a number was divided by zero, or its remainder by zero was asked for.
Why: there is no answer to give, so Blood stops rather than inventing one.
Look for: the value after `/` or `%`, and when it can be zero.

---
This is about whole numbers.

Wrong:

    fn lane(car: u64, lanes: u64) -> u64 { car % lanes }       // lane(7, 0) stops

Right, after deciding that a road with no lanes counts as one:

    fn lane(car: u64, lanes: u64) -> u64 { car % std.num.max<u64>(lanes, 1) }

Usual causes: an average of an empty list, a count that starts at zero, or "%" with a
length that is zero.

Ways out, and what each costs:
- Test for zero first: you decide what the answer is then.
- Return an "Option" or fail: the caller must handle it, and can't miss it.
- "requires lanes != 0": moves the duty to the caller, who is trapped if wrong.
