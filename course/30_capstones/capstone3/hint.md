1: a `match` with one arm for each variant, calling `eval` on the parts.
2: look at the token with `peek` and add 1 to `at`. For `(`, call `parse_expr`, then insist on
`)`. Otherwise `std.num.parse_i64` reads a number; turn its failures into `Syntax`.
3: copy the shape of `parse_expr`, one level down: other signs, and `parse_factor` below it.
