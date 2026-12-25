A `fail` leaves at once, so a closing line further down never ran and the valve stayed open.
`defer`, placed right after the valve opens, runs the closing however its block is left after
that: at the end, on an early return or on a failure. A trap is the exception: it skips defers.
