guide: language

What: the code uses something private from a place that is not allowed to.
Why: the code that owns a type can keep its values valid only if outsiders can't bypass it.
Look for: the name in the message, its `priv` declaration, and which namespace your code is in.

---
"priv" marks what belongs to the inside. Building, matching or taking apart a value through
a "priv" field is allowed only in the type's own home: its namespace, in its package.

Wrong: taking the code out of a locker from another namespace.

    // in the namespace "hall"
    pub struct Locker { priv code: u64 }

    // from another namespace, with a "locker" in hand
    let hall.Locker { code } = locker

Types marked "linear" are protected the same way.

Ways out:
- Call a public function that the type offers. If it offers none for what you need, add one
  in the type's namespace.
- Removing "priv" also works, but then any code can make any value, and the type can no
  longer promise anything about it.
