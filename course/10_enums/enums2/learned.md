A variant carries its own data, and only the arm that matched it can name that data. Code for
one case can't read another case's value, because there is no such value to read.
Naming a value in a pattern doesn't use it: an arm that ignores it compiles and may be wrong.
