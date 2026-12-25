guide: language

What: a `match` or `catch` has no arm for at least one case that can happen.
Why: if that case arrived, there would be nothing to run and no value to give back.
Look for: every case the value can be, and compare it with the arms written.

---
Wrong: a number can be far more than 0 or 1.

    fn legs(n: u64) -> str {
        match n {
            0 => "none",
            1 => "one",
        }
    }

Right, with a last arm for everything else:

    fn legs(n: u64) -> str {
        match n {
            0 => "none",
            1 => "one",
            _ => "many",
        }
    }

Usual causes:
- A variant was forgotten, or added to the "enum" or error type later.
- Numbers and text have too many values to list, so they need a last "_" arm.
- An arm with an "if" condition can be skipped, so it does not cover its case on its own.

Ways out:
- Write an arm for each missing case. If a variant is added later, Blood points here again.
- Write a "_" arm for "everything else". It is shorter, but a variant added later slips into
  it without any warning. In a "catch", "_ => ?" passes the other errors on to the caller.
