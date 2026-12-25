`24u32` made `per_crate` a `u32`, while `crates` is a `u64`. Blood won't quietly convert one
side to suit the other: you chose those sizes, so changing one is your decision.
Both sides must agree. A number written without a suffix can take its type from its
neighbour; once it has a type, it takes an explicit `.to_u64()` to change it.
