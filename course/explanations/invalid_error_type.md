guide: effects

What: something that can't serve as an error is raised, or listed after `fails`.
Why: an error is a value that travels back to callers, and only some types can do that.
Look for: what follows `fail`, and each type inside `fails { .. }`.

---
An error is a "struct" or an "enum" that owns its data.

Wrong: a bare number is raised.

    fn split_even(n: u64) -> u64 fails { std.NotFound } {
        if n % 2 == 1 { fail n }
        n / 2
    }

Right, a small type that says what went wrong and carries the number:

    struct Uneven { n: u64 }

    fn split_even(n: u64) -> u64 fails { Uneven } {
        if n % 2 == 1 { fail Uneven { n } }
        n / 2
    }

Usual causes:
- "fail" with a number or text.
- A "linear" type, or one that holds something "linear", used as an error.
- The name of a service listed after "fails".

Ways out: declare a "struct" for one kind of error, or an "enum" for several.
