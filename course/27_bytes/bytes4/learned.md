Bytes from outside are not text until they have been checked. to_str checks them once and
fails with std.Malformed at the bad spot, so damage is reported where it comes in, and code
holding the str can rely on it. from_utf8_lossy never fails: it puts U+FFFD in its place.
