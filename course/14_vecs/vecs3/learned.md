`for reading in readings` only lends each item, so it can't be written to. `for x in mut xs`
reaches the item stored in the Vec, so the change stays. It needs a `mut` Vec, which is why
the caller of `correct` says `mut` and can see that the readings will change.
