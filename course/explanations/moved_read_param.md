guide: ownership

What: a function tried to keep, or give away, something it was only lent.
Why: a plain parameter is a loan. The caller still owns the value and goes on using it.
Look for: where the parameter, or a part of it, is returned, stored or handed to a new owner.

---
A parameter written "name: str" is lent to the function (a read borrow). The function
may look at it. It may not become the owner of it, or make something else the owner.

Wrong: "word" is lent, but the answer would keep it after the call is over.

    fn lone(word: str) -> Option<str> {
        .Some(word)
    }

An "Option<str>" owns its text, so it would now own the word, and so would the caller.

Usual causes: wrapping a parameter in a value that is handed back, returning a parameter
or one of its fields, or putting it into a struct.

Ways out, and what each costs:
- Ask for the value with "move" on the parameter: no copy, but the caller can't use it
  afterwards.
- Keep a clone instead: the caller keeps the value, and there is a second one in memory.
- Hand back a "view" of it instead of the value itself: no copy, but the caller's value
  stays borrowed for as long as the view is used.
- If the function only needs to read, don't keep the value at all.
