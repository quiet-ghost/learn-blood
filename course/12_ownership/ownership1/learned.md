`name` was only lent to `new_card`, but a `Card` keeps its `holder` after the call. Storing
the lent text would leave two owners to free it. A function that has to keep what it
borrowed needs text of its own, and then the caller's stays where it is.
