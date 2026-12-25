Waiting on the bank with no limit meant the till stood still for as long as the bank liked.
with_timeout sets the limit, cancels the work that overran it, and turns lateness into a
failure. A failure has to be handled, so "too slow" gets an answer of its own.
