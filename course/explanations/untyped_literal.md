guide: language

What: a value is written in the code and nothing says which type it should be.
Why: number types differ in range and sign, so Blood will not pick one for you.
Look for: the value at that line and column, and any `let` with no `: Type` leading to it.

---
Wrong: a list of which kind of number?

    let primes = [2, 3, 5]

Right:

    let primes: Vec<u64> = [2, 3, 5]

You don't need this everywhere. A value takes its type from the place it goes to: a parameter,
a field, a return type, or something it is added to or compared with whose type is known. The
message appears when no such place exists. The line shown may be a later one that uses such
a "let", so fix it where the value was first written.

Ways out:
- Write the type on the "let". It is the easiest to read.
- Write the type at the end of the number itself, with no space between them.
- Pass the value straight into the place that already states a type.

Choose the type by what the number can be: "u64" for counts that are never negative, "i64" if
it can go below zero.
