`?` means "take the value, or return `.None` from this function now". The second lookup only
runs when the first found something, and the successful path reads from top to bottom.
It hides which step failed: when the caller needs to know, a plain `.None` is not enough.
