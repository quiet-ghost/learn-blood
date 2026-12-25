guide: std

What: text was split in the middle of a character, or holds bytes that are not text.
Why: text is stored as bytes, and some characters take several. Half of one is not text.
Look for: where the slice positions come from: a fixed number, a length or a count.

---
"s.len()" and "s[a..b]" count bytes, not characters. "a" is one byte, but "é" is two.
(The other cause, bytes that are not text, comes from C code.)

Wrong: "skip the four letters before the colon", which are five bytes here.

    let line = "café:ok"
    let tail = line[4..]                    // starts inside "é"

Right, asking the text where the colon is:

    let colon = line.find(":") ?? 0
    let tail = line[colon + 1..]            // "ok"

Usual causes: cutting text to a fixed length, or computing positions from a character
count.

Ways out, and what each costs:
- Positions from "find" are always boundaries.
- "floor_char_boundary(i)": the nearest boundary at or before "i".
- "is_char_boundary(i)": test first and choose what to do.
- "for c in s.chars()": work character by character, which is more code.
