The tests show how `total` is meant to be called: with a whole list or with part of one.
`laps[1..]` is a slice, and `total` asks for a whole `Vec`.
Change what `total` accepts. Its body can stay as it is.
