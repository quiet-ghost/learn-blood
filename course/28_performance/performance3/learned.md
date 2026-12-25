Overflow traps by default, because a total that silently wraps is a wrong answer that looks
right. A hash is the other case: dropping the high bits is part of how it is defined, and the
published values only come out that way. Allowing it just where it is meant keeps the trap
everywhere else.
