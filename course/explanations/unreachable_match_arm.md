guide: language

What: a `match` has an arm that can never run, because earlier arms take all its cases.
Why: arms are tried from the top, so such an arm is dead code and usually a mistake.
Look for: the arm Blood points at, and an arm above it that covers the same cases.

---
Wrong: "_" fits every value, so nothing gets past it.

    fn chairs(table: u64) -> u64 {
        match table {
            _ => 2,
            7 => 4,
        }
    }

Right: the narrow cases first, the catch-all last.

    fn chairs(table: u64) -> u64 {
        match table {
            7 => 4,
            _ => 2,
        }
    }

Usual causes:
- "_" written above other arms.
- A lowercase name with no dot in front. It takes any value and gives it that name,
  just as "_" would.
- The same value or variant listed twice.

Ways out:
- Move the wider arm below the narrower ones.
- Delete the arm, if it was a repeat.
