`fails { .. }` is what callers read to know what they must handle, so Blood refuses a `fail`
that it doesn't list. Leaving overselling to the subtraction is a different thing: it traps,
and no caller can catch a trap. `fail` hands the caller a named problem it can answer.
