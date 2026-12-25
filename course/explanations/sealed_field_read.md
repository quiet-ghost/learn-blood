guide: language

What: the code reads a private field from a package that is not allowed to see it.
Why: a package can change how it stores things only if other packages never relied on it.
Look for: the field and type in the message, and the public methods of that type.

---
A field marked `priv` is for the package that declares it. Other packages, including your
code when the type is from the standard library, ask through a method.

Wrong:

    let bytes = std.bytes.Bytes.new()
    let n = bytes.len

Right:

    let n = bytes.len()

Usual causes:
- Reading a field where a method with the same name exists. The `()` matters.
- Reaching into a type from another package.

Ways out:
- Call the public method. For standard types, `blood guide std` lists the common ones.
- If the type is in your own project and has no such method, add one:
  `pub fn T.name(t: T) -> U`. That becomes something other code can depend on.
