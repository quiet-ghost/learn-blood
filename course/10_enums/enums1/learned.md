Adding a variant leaves every `match` that doesn't cover it unfinished, and Blood lists them.
That is the use of naming every variant: a `_` arm would have swallowed the new one silently.
The check is only about missing arms. Whether an old arm still gives the right answer is for
your tests to find out.
