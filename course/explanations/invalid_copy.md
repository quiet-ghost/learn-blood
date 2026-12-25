guide: language

What: a type is marked `Copy`, but something in it can't be copied for free.
Why: `Copy` means duplicating is just copying bytes. That would give two owners of one buffer.
Look for: the field Blood names, and the type it has.

---
"@derive(Copy)" lets values of a type be duplicated without asking. That is only
possible when every field is plain data: numbers, bools, and other "Copy" types.

Wrong: "str" owns memory of its own.

    @derive(Copy)
    struct Tag { name: str }

Right, without the mark:

    struct Tag { name: str }

Usual causes: a "str", "Vec", "Map", view or "linear" field in a type marked "Copy",
or marking a "linear" type itself as "Copy".

Ways out, and what each costs:
- Remove "Copy": clone where you really want a second one.
- Replace the field with plain data, such as a number that stands for the text.
