guide: language

What: a type lacks the trait that is needed, or `Type.name(..)` names a function it lacks.
Why: Blood looks on the type and in its traits, and guesses nothing about what you meant.
Look for: the type and the name in the message, then how that function is declared.

---
A trait is a set of functions that a type promises to have. Two different slips end here.

1. "Type.name(..)" names a function that was never written, or is spelled differently.

Wrong:

    struct Radio { watts: u64 }
    fn Radio.quiet() -> Radio { Radio { watts: 5 } }

    let radio = Radio.quite()

Right:

    let radio = Radio.quiet()

2. The type lacks a trait that the code needs.

Wrong: nothing says how a "Radio" turns into text.

    let label = "$radio"

Right, putting in a part that already can:

    let label = "${radio.watts} W"

The same happens with "==" or "<" on your own type, and in a generic function, where a
"T" can only do what its bounds promise.

Usual causes: a function not written yet or misspelled, a missing "@derive" or "impl",
or a type parameter with no bound.

Ways out, and what each costs:
- Write the function, or fix its name.
- "@derive(..)" writes the obvious version of a trait, using every field.
- An "impl" lets you decide what the trait means; you write and test it.
- A bound on the type parameter: the function then accepts fewer types.
