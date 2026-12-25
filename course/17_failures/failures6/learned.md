A call that can fail can't just be pushed into a list: something must happen on failure.
`try` turns the outcome into an ordinary value, `.Ok` or `.Err`, so a bad line is recorded and
the loop goes on, where `?` would have stopped. To get a number out you `match`, which makes
you decide what a bad line counts for.
