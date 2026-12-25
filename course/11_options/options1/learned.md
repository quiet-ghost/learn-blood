An `Option<u64>` and a `u64` are different types, so each branch has to say which it means:
`.Some(n)` or `.None`. Returning 0 for "no answer" would look like a real amount, and a caller
could add it up without noticing. `.None` can't be mistaken for a number.
