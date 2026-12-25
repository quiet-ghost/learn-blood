`get` handed `waiting` its own copy of a whole queue, heap memory and all, only for the length
to be read. The answers were right, which is why an ordinary test could not object; the budget
could. `get_view` lends the value where it sits in the map, so nothing is copied however long
the queue grows.
