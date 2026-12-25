Bytes don't say how they should be read: the format does. Reading big-endian data as
little-endian gives a wrong number and no error. A Reader moves on after each read and answers
.None when too few bytes are left, so a cut packet is an ordinary result and not a trap.
