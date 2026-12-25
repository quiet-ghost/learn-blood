The surname is text the caller already owns, so it can be lent back: `view str`, no copy.
The envelope line is built inside the function, and nothing owns it once the function ends
unless it is handed over, so it goes back as a `str`.
