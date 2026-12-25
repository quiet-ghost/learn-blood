guide: language

What: Blood doesn't take this type, or this declaration, in the form it is written.
Why: the compiler refuses what it can't give a clear meaning, instead of guessing.
Look for: the sentence in the message: it says what is wrong and often what to write.

---
Wrong: "type" is for adding a rule to a type, and this has none.

    type Cents = u64

Right, a type with a rule:

    type Cents = u64 where self <= 99

Right, or a type of your own that wraps the number:

    struct Cents { raw: u64 }

Usual causes:
- "type" used only to give a type a second name.
- An "enum" with no variants.
- "check" on a type whose rule is about text. For now only "Name(text)" works there,
  which stops the program if the rule is broken.

Ways out: write what the message suggests. A wrapping "struct" is a really new type, so
you reach the value inside as ".raw" and can't pass one where the other is wanted.
