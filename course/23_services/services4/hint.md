In the failure, look at what the second value has and the first is missing.
`write` replaces the whole file, so the new contents must hold the old text too.
The first guest finds no file yet: `std.sys.Fs.exists` can tell you that.
A new way to fail has to be named in `fails`.
