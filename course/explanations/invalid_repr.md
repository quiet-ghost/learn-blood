guide: ffi

What: an `@repr(..)` line asks for a layout that this kind of type can't have.
Why: `@repr` fixes how a value lies in memory, and each kind of type allows only some choices.
Look for: the word inside `@repr(..)`, and whether it stands above a `struct` or an `enum`.

---
Wrong: "C" alone does not say how big an enum's tag is.

    @repr(C)
    enum Kind { Cup, Jug }

Right, naming the number type that tells the variants apart:

    @repr(u8)
    enum Kind { Cup, Jug }

A "struct" takes the other choice:

    @repr(C)
    struct Header { left: u32, right: u32 }

Ways out:
- For a "struct", use "C". For an "enum", name a whole-number type.
- Leave "@repr" out when the value never crosses to C. Blood then chooses the layout.
