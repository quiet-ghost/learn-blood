The loop needs two values: the digits still to be added, and the sum so far.
Each round takes one digit off the first and adds it to the second.
When no digits are left, `break` with the sum. The whole `loop` is then the
function's result, in place of the hole.
