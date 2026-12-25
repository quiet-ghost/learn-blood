Wrap the call to the bank in `with_timeout`, then decide what a `Timeout` turns into.
`try` and `catch` work here just as they did for your own failures.
