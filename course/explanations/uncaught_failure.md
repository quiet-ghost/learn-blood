guide: effects

What: a failure travelled up to the end of a test with nothing catching it.
Why: a failure can't be ignored: if nobody handles it, the test has failed.
Look for: the failure's name, and which call could raise it for the input the test uses.

---
A "?" passes a failure to whoever called. A test is the last caller, so a failure that
reaches it fails the test.

Wrong, when the test expects a value:

    struct Empty {}
    fn first(n: u64) -> u64 fails { Empty } {
        if n == 0 { fail Empty {} }
        n
    }
    test "zero" { assert first(0)? == 0 }

Right, if 0 is a valid input: the function should not fail on it.
Right, if it should fail: say what the test expects.

    test "zero" { assert (first(0) ?? 99) == 99 }

Usual causes: a check in your function that is too strict, or input that is read
wrongly, so that a good value is refused.

How to find it:
- Look for the "fail" or "?" that raises this error type.
- Ask whether this input should have been accepted.
