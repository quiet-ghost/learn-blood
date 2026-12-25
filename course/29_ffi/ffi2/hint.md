`CTime` does not exist yet. Write it like `CLib` in ffi1, with one line for `timegm`.
C writes into the struct, so how must the parameter be taken? A test calls `timegm` with
`mut`, so if Blood says to drop `mut`, change your declaration instead.
If Blood says the struct does not cross to C, its fields are fine: what is missing is
the annotation above the struct.
