A `Vec<u64>` parameter accepts only a whole Vec, and `laps[1..]` is a slice: a view of part
of one. A `[u64]` parameter takes both and copies nothing, so it is the better choice for a
function that only reads.
