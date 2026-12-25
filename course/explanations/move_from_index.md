guide: ownership

What: an item was about to be moved out of a list by its position.
Why: the list would be left with a hole that later code could read.
Look for: an element such as `list[i]`, or a field of one, being given away or kept.

---
A list owns its items. "list[i]" lets you look at one, but not take it away, unless it
is a small plain value such as a number, which is simply copied.

Wrong:

    fn enroll(move name: str) { }
    let names: Vec<str> = ["ann", "bo"]
    enroll(move names[0])

Right, giving away a copy:

    enroll(names[0].clone())

Usual causes: writing "move" in front of an element, or of a field of one, to pass it
on, store it or put it in a new variable.

Ways out, and what each costs:
- ".clone()": the list is unchanged, and you pay for a copy.
- "list.remove(i)" or "list.swap_remove(i)": takes the item out. They fail with
  "std.NotFound" past the end, and change the order or shift the later items.
- "std.mem.replace(mut list[i], other)": takes it and leaves "other" in its place.
- "for x in move list": takes every item, and uses up the list.
