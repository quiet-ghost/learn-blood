A dot call only finds functions named after the type. `fn display(t: Timer)` is an ordinary
function, whatever its first parameter is. `fn Timer.display(t: Timer)` is a method.
A constructor such as `Timer.from_minutes` keeps the sum that turns minutes into a `Timer` in
one place, so no caller has to repeat it or get it wrong.
