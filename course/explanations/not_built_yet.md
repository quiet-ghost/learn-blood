guide: language

What: Blood can read this form, but can't run it yet.
Why: that part of the language isn't built, so it is refused rather than guessed at.
Look for: the line it names, and any other shape that the message suggests.

---
The form a newcomer is most likely to write is a call of something in brackets, such as a
function that is stored in a field.

Wrong:

    struct Step { f: fn(u64) -> u64 }

    let step = Step { f: { x => x + 1 } }
    let n = (step.f)(1)

Right, giving the function a name first:

    let f = step.f
    let n = f(1)

The way out is to write the same thing in smaller steps: put the part in brackets into a
"let", then use that name. It costs one line.
