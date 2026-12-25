guide: language

What: a call broke a condition the function states it needs from its callers.
Why: the function is only written for inputs that meet the condition, so it stops at the door.
Look for: the `requires` line, and the values at the call that is blamed.

---
"requires" is a promise the caller makes. It is checked when the function is entered.

Wrong: an empty list has length 0.

    fn root(n: u64) -> u64
        requires n > 0
    { n }

    fn of_list(xs: Vec<u64>) -> u64 { root(xs.len()) }

Some built-in operations use the same trap: "s.push_byte(b)" takes only ASCII bytes.
If the values are written into the call and always break the rule, Blood refuses the
program before running it ("contract_violation_static").

Usual causes: an edge case such as 0 or an empty list that the caller did not consider.

Ways out, and what each costs:
- Check before calling: the caller decides what to do instead.
- Change the function to answer "Option" or to fail, if bad input is expected: every
  caller then has to handle it.
- Loosen "requires" only if the function really works for those values.
