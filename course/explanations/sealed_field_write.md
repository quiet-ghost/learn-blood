guide: language

What: the code tries to set or change a `priv` field from outside the type's own namespace.
Why: the type's own code can keep the field valid only if nothing else can change it.
Look for: the field, its `priv` declaration, and what functions the type offers instead.

---
"Sealed" means only the type's home may do it: the same package and the same namespace.

Wrong: "notch" belongs to the inside of "Dial".

    // in the namespace "panel"
    pub struct Dial { priv notch: u64 }

    // from another namespace, with a "dial" in hand
    dial.notch = 3

Usual causes: changing the field directly, or lending it out as "mut".

Ways out:
- Call a public function of the type that makes the change. It is the place to check the
  new value.
- If there is none, add one in the type's namespace.
- Removing "priv" lets everyone write anything, so no rule about the field holds any more.
