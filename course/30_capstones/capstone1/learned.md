The stubs compiled and answered wrongly: every line was refused and nothing was counted.
Text from outside has many ways to be wrong, and each must become `BadLine` with its number:
`parse_u64` alone cannot say which line it was. A tie goes to the path seen first because a
`Map` keeps insertion order (until something is removed) and an equal count does not win.
