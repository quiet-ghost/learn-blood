The division happens before anything becomes an `f64`, so the fraction is
already gone when `.to_f64()` runs.
Convert first, then divide. Both sides of `/` must be the same type.
