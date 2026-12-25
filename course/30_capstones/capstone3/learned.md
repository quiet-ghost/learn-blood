The stubs never looked at the tree or the tokens. An `Expr` is built from smaller `Expr`s, so
functions that call themselves and each other follow its shape. Which parser function calls
which decides what binds tighter, so `eval` handles one node at a time and needs no rules of
precedence. Text that is not a sum ends as a `CalcError` the caller can act on.
