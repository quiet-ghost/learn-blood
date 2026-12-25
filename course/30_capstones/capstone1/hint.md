Work from TODO 1 downwards; each has a test of its own.
1: `split`, then check the number of parts. `std.num.parse_u64` can fail in two ways, so
catch both and fail with `BadLine` instead.
2: for the hits, read the old count, defaulting to 0, then `insert` one more.
3: `hits.keys_view()` lends you the keys, in the order they were first added. Walk them and
remember the best so far. Only a larger count replaces it.
