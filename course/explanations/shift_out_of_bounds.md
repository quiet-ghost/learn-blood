guide: traps

What: a number was shifted by as many bits as its type has, or more.
Why: such a shift has no agreed result: processors give different answers.
Look for: the number after `<<` or `>>`, and the width of the type on the left.

---
A "u32" has 32 bits, so it can be shifted by 0 to 31. A "u64" by 0 to 63.

Wrong:

    fn bit(n: u64) -> u32 { 1u32 << n.to_u32() }     // bit(32) stops

Right:

    fn bit(n: u64) -> u64 { 1u64 << n }              // fine up to 63

Usual causes: a loop that runs one step too far, or a shift count taken from input.

Ways out, and what each costs:
- A wider type: more room, same limit further on.
- Check the count first and decide what a large one means.
- "@overflow(wrap)" on the function keeps only the low bits of the count, which is
  rarely what you meant.
