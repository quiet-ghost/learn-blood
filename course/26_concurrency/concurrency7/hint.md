Start with the signature from the task. The body can be a single `par_map` call.
The closure takes one pixel and returns its new brightness. It can use `by` directly.
To stop at 255, compare the sum with 255, or use `std.num.min(a, b)`.
