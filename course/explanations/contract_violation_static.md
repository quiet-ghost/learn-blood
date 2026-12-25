guide: language

What: Blood can see, before running, that a value always breaks a rule that was stated.
Why: a program that is certain to break its own rule is better refused than run.
Look for: the `requires` or `where` rule, and the value written where the rule applies.

---
A function can demand something of its callers ("requires"), and a type can limit its
values ("type .. where"). When a value written in the code can't possibly meet the
rule, Blood refuses the program.

Wrong:

    fn root(n: u64) -> u64
        requires n > 0
    { n }
    let r = root(0)

Wrong:

    type Dozen = u64 where self <= 12
    fn crowd() -> Dozen { 13 }

Right:

    let r = root(9)
    fn crowd() -> Dozen { 12 }

Usual causes: a test or a default that passes 0, or a number past the limit of a type.
The same code is used for "move" or "mut" written inside a rule.

Other values are checked while running, and stop the program there. So does a call
like "Dozen(13)".

Ways out, and what each costs:
- Pass a value that meets the rule.
- If bad input must be turned away, make the function answer an "Option" or fail, and
  drop the "requires": every caller then has to handle it.
- Change the rule, if the value should be allowed.
