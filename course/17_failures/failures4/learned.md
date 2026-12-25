A `catch` must answer every way its block can fail, and one arm covered only one of three.
Blood checks the arms against the error type, so a forgotten case is a compile error instead of
a surprise at run time. Without a `_` arm, a variant added later is reported here too.
