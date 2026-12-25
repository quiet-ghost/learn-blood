`1..days` stops before `days`, so the last day's coins never reached the jar: 6, not 10.
`a..b` leaves `b` out, which suits positions counted from 0; `a..=b` keeps it, for counting
from 1 to n. With `days` at 0, `1..=0` runs no rounds, so the empty jar needs no special case.
