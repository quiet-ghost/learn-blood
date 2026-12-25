`day.clone()` asks the heap for room, once for every day.
`sorted` already has room. For each day: empty it, push the day's readings
into it one by one, then sort it and take the middle item from it.
Without the emptying, one day's readings would pile up on the next.
