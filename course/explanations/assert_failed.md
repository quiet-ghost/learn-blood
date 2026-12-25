guide: testing

What: an `assert` in a test turned out to be false.
Why: a test states what should be true. This one says the program does something else.
Look for: the values shown, the input that led to them, and the function that computed them.

---
"assert a == b" shows both sides when it is false: first what your code gave, then what
the test expected, in the order they are written. "std.test.fail_msg" fails the same
way, with a message of your own.

Wrong:

    fn twice(n: u64) -> u64 { n + 2 }
    test "doubling" { assert twice(5) == 10 }       // values: 7 != 10

Right:

    fn twice(n: u64) -> u64 { n * 2 }

Usual causes: an off-by-one in a range, a forgotten case, or a change made to a copy
instead of the original.

How to find it:
- Work the failing input through by hand, line by line.
- "dbg(value)" prints a value and passes it on.
- "blood test -k NAME" runs just the tests whose name contains NAME.
- Fix the code, not the expected value, unless the test itself is wrong.
