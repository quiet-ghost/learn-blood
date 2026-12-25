The trap means that something asked for heap memory while the budget was zero.
Which call in `waiting` hands back a copy of a whole `Vec`?
The header shows the call that lends it instead. It returns an `Option`,
and `if ... is .Some(name)` gets at what is inside.
If Blood says that `[]` has no element type, do not give it one: `??` with an empty
list does not suit a list on loan. Use the `if` form.
