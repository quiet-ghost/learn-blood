`print_scores` only asks for `std.sys.Stdio`, so `main` can give it the real screen and a test
a `Capture`. Reading the output back turns "it looks right" into an assert on every
character, including the newlines and the empty board that are easy to miss by eye.
