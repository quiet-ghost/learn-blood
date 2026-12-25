A plain `let` has to succeed every time, and `.Some(fee)` doesn't match `.None`. The `else`
block says what happens then, and it has to leave, so `fee` always holds a value afterwards.
How to leave is a choice: `continue` skips one item, `return` gives up on the whole function.
