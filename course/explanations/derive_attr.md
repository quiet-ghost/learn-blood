guide: language

What: Blood refused to write the code that an `@derive(...)` line asks for.
Why: derived code is built from the type's parts, and this request cannot be built that way.
Look for: the message, which gives the reason, and the names inside `@derive(...)`.

---
`@derive` asks Blood to write a trait implementation for you.

Wrong: a type gets `.clone()` by itself, from its fields, so `Clone` is not something to
derive.

    @derive(Clone)
    struct Name { text: str }

Right:

    struct Name { text: str }

    let copy_of_it = name.clone()

Usual causes:
- Deriving `Clone`.
- A derive above something other than a `struct` or `enum`, such as a function.

Ways out:
- Remove that one name from the list and keep the others.
- Give the derive what the message asks for.
- Where the message suggests it, write the `impl` yourself. You decide what it does, and you
  have to keep it in step with the type when it changes.
