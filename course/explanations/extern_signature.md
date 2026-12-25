guide: ffi

What: a function declared for C has a parameter or result that cannot cross to C.
Why: C knows nothing of Blood's own types, so each value needs a shape that both agree on.
Look for: the parameter or result the message names, in the `extern service` block.

---
An "extern service" lists functions written in C. Numbers cross as they are. Much else
needs a shape of its own.

Wrong: C has no "str".

    extern service Shell {
        fn puts(text: str) -> i32 = "puts"
    }

Usual causes:
- "str", "Vec" or "Option<u64>" as a parameter. For all three the message may speak of "str".
- A struct of your own with no "@repr(C)" above it, so its memory layout is not fixed to
  the one C uses. Blood's message may say that a record must be flat.

Ways out, and what each costs:
- Use numbers, or a slice such as "[u8]", which C receives as a pointer and a length.
- Put "@repr(C)" above a struct of plain fields: its fields must then match the C
  declaration one by one, and Blood cannot check that they do.
- For text, "std.ffi.CStr" is the NUL-ended form C expects. See "blood guide ffi".
