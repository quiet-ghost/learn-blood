guide: language

What: something about a type parameter, the part in `<...>`, is missing, extra or unsuitable.
Why: generic code is finished only when Blood knows which real types it is working with.
Look for: how many types the declaration asks for, and how many this line writes or implies.

---
A type argument is the type you put inside "<...>".

Wrong: a list of what?

    fn length_of(items: Vec) -> u64 { items.len() }

Right:

    fn length_of(items: Vec<u64>) -> u64 { items.len() }

Usual causes:
- "Vec", "Map" or your own generic type written without its "<...>".
- "<...>" written on something that takes none, or with the wrong number of types.
- "T.name()" inside a generic function when "T" has no bound that provides "name".
- A plain "<T>" given a "linear" value, one that must be used exactly once.

Ways out: the message usually says which of these it is.
- Write the type between the brackets. It is clear, but ties that line to one type.
- Add a bound, "<T: TheTrait>". The function then accepts only types with that trait.
