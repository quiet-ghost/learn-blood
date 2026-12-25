guide: language

What: a piece of text starts with a quote and has no closing quote.
Why: without the second quote, Blood cannot tell where the text ends and the code goes on.
Look for: the first text missing its closing quote. The line shown may be far below it.

---
Wrong:

    let name = "Ada

Right:

    let name = "Ada"

Text may run over several lines, so one missing quote makes every later quote pair up
wrongly. The message then points at whichever quote is left over at the end. Start at the
line shown and read upward.

Usual causes:
- The closing `"` was left out or deleted.
- A quote inside the text closed it early, which leaves a later quote unpaired. Write a quote
  that belongs to the text as `\"`.
- A backslash just before the closing quote turned it into part of the text. Write a
  backslash itself as `\\`.

    let said = "she said \"go\""
