The starter used `service` one line before `let` made it. A name exists from its `let`
downwards, so each value has to be made above the lines that need it. That way no line can
read a value that isn't there yet.
