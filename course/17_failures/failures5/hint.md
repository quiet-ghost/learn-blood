Don't add the standard errors to `fails`: `quantity` should turn them into `NotANumber`.
Wrap the call to `parse_u64` in `try` and `catch`. It can fail with `std.Malformed` and with
`std.Overflow`.
Then check the number, and give `TooMany` both of its values.
