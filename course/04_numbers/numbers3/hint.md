`width * height` is worked out as a `u16`, and only the answer is converted.
By then it is too late.
Give the multiplication two values that already have the larger type.
