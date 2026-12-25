Both tasks change `faults`, which was made outside them. Make it an atomic instead.
It needs three changes: how it is made, how each task adds to it, and how it is read at the end.
