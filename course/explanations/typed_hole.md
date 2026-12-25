guide: language

What: the code still has a blank to fill in, written like `?1: u64`.
Why: the blank is not a value, so there is nothing to run until you write one.
Look for: the type written after the colon, and the names the message lists as available there.

---
A hole stands where an expression belongs, also in the middle of a larger one:

    fn framed(width: u64) -> u64 {
        (?1: u64) + 2
    }

The type says what kind of value has to go there. Replace the whole hole, including "?1", the
colon and the type:

    fn framed(width: u64) -> u64 {
        width + 2
    }

The message is a help, not only a complaint. It lists the values you can use at that spot,
with their types. You can also put a hole in your own code, run the check, and read what
Blood expects there.

If several lines are needed, write them where the hole is, and let the last one be the value.
