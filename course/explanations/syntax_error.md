guide: language

What: Blood could not read the code: some text is not in a shape the language allows.
Why: it has to make out the structure of the code before it can check what any of it means.
Look for: the line and column, and the message. If that looks right, check the line above.

---
Blood stops at the first thing it cannot read, so there may be more after you fix this one.
The message often says what it expected, or how Blood writes what you wrote.

Wrong: a parameter without the colon between its name and its type.

    fn wider(a u64, b: u64) -> u64 { a + b }

Right:

    fn wider(a: u64, b: u64) -> u64 { a + b }

Usual causes:
- A missing ":", ",", "=>" or "->".
- A keyword used as a name, or a field written twice in the same braces.
- A habit from another language. Comments are "//" only, never "/* */". Paths use dots,
  never "::". There are no macros: a name is not followed by "!". There is no "&": you pass
  "x", or "mut x" when the function may change it. There is no "as": convert with a method
  such as "x.to_u64()".

The way out is to fix the spot the message points to and check again. It costs nothing in
behavior: until Blood can read the file, none of it runs.
