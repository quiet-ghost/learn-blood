A `Set` drops repeats by itself, so the number of different names is simply its `len()`.
`for_each` hands a closure every key with its value, in insertion order while nothing has been
removed. A name kept in a new list must be cloned, because the map keeps its own.
