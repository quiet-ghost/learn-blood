Cloning each day asked the heap for a new `Vec` in every round. `clear()` drops the items but
keeps the room, so one buffer, made once by the caller, serves every day and every call.
A day too big for that room would make the `Vec` grow, and the budget would report it.
