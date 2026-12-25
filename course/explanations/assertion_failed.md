guide: language

What: the program stopped because a condition that must hold was false.
Why: carrying on with a value that breaks a stated condition would spread wrong results.
Look for: the line named: an `assert`, or a value made into a type that has a `where` rule.

---
Two situations give this trap.

1. A value breaks the rule of its type.

    type Even = u64 where self % 2 == 0

    fn pair_count(n: u64) -> Even { Even(n) }      // pair_count(3) stops

"Even(n)" means "check it, and stop if it is wrong". "Even.check(n)" answers ".None"
instead of stopping.

2. An "assert" that is not written directly in a "test" block is false.

    fn middle(low: u64, high: u64) -> u64 {
        assert low <= high                         // middle(9, 2) stops
        low + (high - low) / 2
    }

Ways out, and what each costs:
- Use "check": no stop, but the caller must handle ".None".
- Test the value first with "if": you decide what happens otherwise.
- Fix the calculation that produced the value.
- Loosen the rule only if the value really is valid.
