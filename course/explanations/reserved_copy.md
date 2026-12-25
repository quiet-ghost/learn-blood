guide: language

What: a method of yours has a name the language keeps: `copy`, `clone` or `to_owned`.
Why: a call by such a name always means the language's own, so nothing else may answer it.
Look for: the `fn` line with that name, also inside a `trait` or `impl`.

---
Wrong:

    struct Radio { watts: u64 }
    fn Radio.clone(l: Radio) -> Radio { Radio { watts: l.watts } }

Right: leave it out. A struct like this one can be cloned without it.

    struct Radio { watts: u64 }

    let second = radio.clone()

In a "trait" or "impl", the name "to_owned" is kept too.

Ways out:
- Delete your function if it only copied the value.
- If it does something else as well, give it a name that says what, and update the calls.
