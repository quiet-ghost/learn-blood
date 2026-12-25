The messages name a trait that `Seat` is missing, and it is not the only one. Put them all
on one `@derive(..)` line above the struct. `book` and `taken` also keep copies of a seat
(`insert`, `push`), and the tests compare seats and put one into text.
If it compiles but the list is in the wrong order, look at which field a derived `Ord`
compares first.
