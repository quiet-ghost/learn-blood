`degrees_off` called `CLib.abs`, but a C function exists for Blood only once an
`extern service` declares it; listing the name in `package.blood` only permits it. The
declaration is all Blood has to go on, so copy the types from C's own prototype.
