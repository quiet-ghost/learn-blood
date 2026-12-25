Dividing a whole number by zero is a trap, so a day with no customers has to be settled
before the division is reached. `&&` and `||` run their right side only when the left side
hasn't decided the answer, so their order matters: `customers == 0 || takings / customers < 5`
is safe, and the same two tests the other way round still trap.
