The same addition needs a different answer at the limit in different places: a play number
should go round to 0, but a volume that jumped from 250 to 4 would be a nasty bug.
Plain `+` traps and does not guess. `wrapping_add`, `saturating_add` and `clamp` say which
behaviour you mean, to Blood and to whoever reads the code next.
