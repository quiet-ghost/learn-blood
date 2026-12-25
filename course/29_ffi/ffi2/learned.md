`CTime` did not exist, and `Tm` was not fit for C. C finds a field by its distance from the
start of the struct, so `@repr(C)` keeps Blood from rearranging them. `mut date: Tm` says that
C may write through the pointer, which is why the call says `mut` and `wday` can be read
afterwards. Blood cannot compare any of this with the C code: getting it right is up to you.
