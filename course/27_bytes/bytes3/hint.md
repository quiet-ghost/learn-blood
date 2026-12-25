Make a reader over `packet`, then read the three values in the order the task lists them.
Because `decode` returns an `Option`, `?` after a read gives up with `.None` for you.
At the end, wrap the finished `Reading` in `.Some`.
If a number comes out wrong, check which byte order you read it in.
