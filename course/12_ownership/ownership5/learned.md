There was one `Colour`, and each `move` parameter or field wanted to take it. A `Copy` type
is copied at every hand-over, so the giver keeps its own. That is safe for three numbers,
which own no memory. With a `str` inside, Blood would refuse.
