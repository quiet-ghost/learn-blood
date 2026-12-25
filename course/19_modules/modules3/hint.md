Only code in `modules3.garden` may write `level`, so the new method goes there.
It changes the barrel, so its first parameter is `mut barrel: Barrel`.
It should end with `level` at the sum or at `capacity`, whichever is smaller.
