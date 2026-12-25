1: wrapping is what you saw with hashes: `@overflow(wrap)`, or `wrapping_add` for each byte.
2: build it in a `std.bytes.Bytes`: `push_byte`, `push_u16_be`, `push_bytes`, then `into_vec`.
The check byte covers what is in the buffer before you push it.
3: `std.bytes.Reader.new(frame)` hands out the parts with `u8`, `u16_be` and `take`, each as
an `Option`. What `take` gives is a view that holds the reader: copy it with `.to_vec()`
before you read on. Check the length before you take the payload.
