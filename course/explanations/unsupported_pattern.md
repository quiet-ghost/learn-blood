guide: language

What: a pattern in a `match`, `let` or `is` is one that can't be used there.
Why: a pattern must be something Blood can test exactly and take apart.
Look for: the pattern Blood points at, and the sentence that says what to write instead.

---
Wrong: "Dwn" has no dot and is no variant.

    enum Gate { Up, Down }

    fn floor_of(g: Gate) -> u64 {
        match g {
            Dwn => 1,
            .Up => 2,
        }
    }

Right: the variant as declared, with its dot.

            .Down => 1,

Another: a number with a decimal point has no pattern.

    match score {
        1.5 => 1,
        _ => 0,
    }

Right, comparing in an "if":

    if score == 1.5 { 1 } else { 0 }

Ways out: follow the message. An "if" condition can test anything that a pattern can't.
