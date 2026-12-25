A `Vec` holds as many items as were pushed, so its length is only known while running.
Positions start at 0, which puts the last item at `len() - 1`; position `len()` is already
past the end. An empty list has no last item at all.
