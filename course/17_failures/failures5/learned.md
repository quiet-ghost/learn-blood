`parse_u64` fails with standard errors, which callers of `quantity` shouldn't need to know
about. Catching them and failing with your own keeps one error type in the signature. The
numbers carried in `TooMany` let whoever catches it write a useful message.
