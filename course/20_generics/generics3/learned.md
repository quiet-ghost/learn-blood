Nothing said that a `T` could be compared, so `>` and `==` were refused. Blood checks a generic
body against its bounds, not against the types you happen to call it with. `Ord` and `Eq` are
what the body may rely on, and a type without them is refused at the call.
