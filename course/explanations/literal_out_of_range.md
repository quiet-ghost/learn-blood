guide: language

What: a number or a quoted character in the code doesn't fit the type it has to be.
Why: the type cannot hold it, and cutting it down would silently give you a different value.
Look for: the number or character, and the type of the place it goes into.

---
Wrong:

    let shade: u8 = 300
    let mark: u8 = 'é'

Right:

    let shade: u16 = 300
    let mark: u32 = 'é'

What each type holds:

    u8    0 to 255
    u16   0 to 65535
    u32   0 to 4294967295
    u64   0 to 18446744073709551615
    i8    -128 to 127

A quoted character stands for its number. As a "u8" it has to be plain ASCII, such as
'a', '7' or '?'; letters with accents and other symbols are not.

The "i" types ("i8", "i16", "i32", "i64") allow negative numbers. The "u" types don't, so
"-1" is out of range for every one of them. A negative position does not count from the
end of a list.

Ways out:
- Use a wider type. It takes more memory, and other places may have to change type with it.
- Use a signed type if the number can be negative. It reaches only half as far upward.
- Correct the value, if it was a typo.
