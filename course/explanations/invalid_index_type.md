guide: std

What: a position in a list, slice or text has a type that can't be used as one.
Why: positions count from 0 upward, so they must be a whole number that is never negative.
Look for: what stands between `[` and `]`, and the type it was declared with.

---
Wrong: "i64" can be negative.

    fn nth(xs: Vec<u64>, at: i64) -> u64 { xs[at] }

Right:

    fn nth(xs: Vec<u64>, at: u64) -> u64 { xs[at] }

"u8", "u16" and "u32" also work as positions.

Ways out:
- Declare the number as "u64" from the start. This is usually the fix.
- If it must stay signed, check that it isn't negative and then convert it with
  ".to_u64()". You decide what a negative number means.
