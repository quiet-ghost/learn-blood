guide: ownership

What: something was still looking into a value when it was changed, moved or about to go away.
Why: the one looking would be left with changed or freed memory.
Look for: where the view was taken (Blood's note) and the last line that uses it.

---
A slice, an item such as "pages[0]" that isn't copied for free, or "get_view" does not
copy. It looks into the value. That look lasts until its last use. The same goes for
"let b = a" when "a" is text or a list. A number is simply copied.

Wrong: the list is given away while "front" still looks into it.

    fn shred(move pages: Vec<str>) { }

    let pages: Vec<str> = ["intro"]
    let front = pages[0]
    shred(move pages)
    let n = front.len()

Usual causes: keeping an item or a slice and then adding to, clearing, changing or moving
the list or text it came from.

Ways out, and what each costs:
- Finish with the view before the value changes or moves. Costs nothing.
- Take an owned copy instead of a view: safe to keep, takes memory.
- Keep a position or a number instead of the piece itself, and read it again later.

The same code also covers a task started inside "scope" that would outlive it.
