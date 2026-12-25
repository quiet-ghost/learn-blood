`+` adds numbers, and a `str` has no `+`. Blood refuses it instead of guessing what you meant.
Text is built in one of two ways: all at once, as `"$a and $b"`, or bit by bit with `push`.
`push` grows the text you already have, so a loop doesn't copy the whole of it on every turn.
