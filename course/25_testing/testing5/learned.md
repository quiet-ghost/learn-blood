`door_sign` called `seats_left` with more sold than there are seats, which its `requires`
forbids. The trap blamed the caller, so the caller has to deal with that case first. Without
the rule, the mistake would have surfaced inside the subtraction, far from its cause.
