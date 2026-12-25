guide: language

What: something doesn't fit what was declared for it, or Blood cannot tell what type it is.
Why: each place holds one type, known before running, and Blood does not convert unasked.
Look for: `expected` and `found`, or else the function and trait that the message names.

---
Wrong: one branch gives text and the other a number.

    fn tally(n: u64) -> str {
        if n == 0 { "none" } else { n }
    }

Right:

    fn tally(n: u64) -> str {
        if n == 0 { "none" } else { "$n" }
    }

"()" means "no value". It explains two common messages:
- Expected a type, found "()": nothing is handed back. The last expression of a body is its
  value, so it may be missing, or turned into a "let". An "if" used as a value needs an
  "else", or there is no value when the condition is false.
- Expected "()", found a type: a value is handed back where none is wanted. Often the
  function has no "-> Type" after its parameters.

Other causes:
- Two number types mixed in one calculation.
- The "else" after a "for" giving another type than the "break" inside it.
- An "Option<T>" used as if it were the "T" inside.
- "=" in a condition where "==" was meant: "=" stores a value and gives "()", not "bool".
- "found ?0": the type is still unknown, as with a "[]" that nothing is ever put in.
- A type declared with a "where" rule, when Blood cannot show that the value obeys it. The
  message says how to check.
- An "impl" that lacks a function of its trait, or has one that the trait does not list.
- A function in an "impl" or "layer" that returns another type than the one declared.

Ways out: change the value, convert it with a method, or change the declared type. Changing
the declared type affects every caller. Converting to a smaller or an unsigned number
type can silently change the number.
