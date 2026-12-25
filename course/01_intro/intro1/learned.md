`rows * 10` was accepted and ran, and was still wrong: 10 is as good a `u64` as 12.
Blood checks types, not intentions. A test states the answer you expect, and when an
`assert` fails, the two values show how far off the code is: 30 against 36 for 3 rows.
