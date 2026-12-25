The loop holds two values, `thickness` and `count`, and `continue` handed over only one.
Each round starts from exactly what `continue` passes, so every value has to be listed, in
order, even one that stays the same. Blood refuses a wrong number of values rather than
guess: a count silently left alone would never grow.
