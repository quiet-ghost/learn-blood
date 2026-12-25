guide: language

What: the same name is declared twice in a place where it can only mean one thing.
Why: a later use of the name could not say which of the two it meant.
Look for: both declarations of the name in the message. They may be far apart, or in two files.

---
Wrong: the text after `test` is a name too, so this test clashes with the function.

    fn triple(n: u64) -> u64 { n * 3 }
    test "triple" { assert triple(2) == 6 }

Right:

    test "triple gives three times the number" { assert triple(2) == 6 }

Also wrong: two functions with one name, even though they take different things.

    fn size(word: str) -> u64 { word.len() }
    fn size(list: Vec<u64>) -> u64 { list.len() }

Right:

    fn word_size(word: str) -> u64 { word.len() }
    fn list_size(list: Vec<u64>) -> u64 { list.len() }

Usual causes:
- A test named exactly like a function or constant, or two tests with the same title.
- A definition copied to start a new one and not renamed.
- Expecting the parameter types to tell two functions apart. They don't.
- The same name in two files of one package.
- A trait given to a type twice: two `impl` blocks, an `impl` beside an `@derive` of the
  same trait, or one the standard library already has. The message calls an `impl`
  `Trait_for_Type`.

Ways out:
- Rename one. You then have to update the places that used it.
- Delete one, if they were meant to be the same thing.
- Make each a method of its own type, `fn Word.size` and `fn List.size`. The type is part of
  the name, so they no longer clash.
