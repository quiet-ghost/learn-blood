guide: traps

What: the result of a calculation did not fit in its number type.
Why: wrapping round would give a wrong number silently, so Blood stops the program instead.
Look for: the types in that calculation, the largest values, and subtraction that goes below 0.

---
Each integer type has a range: "u8" is 0 to 255, "u32" up to about 4 billion, and
unsigned types can't go below 0.

Wrong:

    fn apart(a: u64, b: u64) -> u64 { a - b }          // apart(3, 8) stops

Right, taking the smaller from the larger:

    fn apart(a: u64, b: u64) -> u64 {
        if a > b { a - b } else { b - a }
    }

Usual causes: "a - b" on unsigned numbers when b is bigger, adding or multiplying in a
small type, and large running totals.

Ways out, and what each costs:
- A wider type, chosen before the calculation: more memory per number.
- Check first: you decide what the other case means.
- "a.checked_add(b)" and friends fail with "std.Overflow" instead: you handle it.
- "wrapping_add" or "@overflow(wrap)" only when going round to 0 is what you want.
