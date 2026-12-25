Each mistake here was of a different kind. Mixing `u32` and `u64` is refused before anything
runs. A range that takes one step too many is legal, and only a test on the result finds it.
The first kind Blood catches for you; for the second you need tests that look at the output.
