The stubs forgot everything: `load` always gave an empty board and `save` wrote nothing.
A missing file and a broken one look alike if every failure becomes "empty", and the next
`add` would then write over the list. Give a default only for the case it is meant for, and
let the other failures reach the caller.
