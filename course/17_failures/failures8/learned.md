A booking that failed halfway kept what it had already taken. `errdefer` puts each undo next
to its step. It runs only if a failure leaves the block, and only if execution got that far,
so nothing is released that was never held. The newest runs first, undoing steps in reverse.
