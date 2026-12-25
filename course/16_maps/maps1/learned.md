A key may be missing, so `get_view` gives an `Option` and not a number. Blood won't let that
pass for a `u64`: you have to say what a missing key is worth. `let ... else` deals with that
case first and leaves a value you can use. A map only knows what was inserted into it.
