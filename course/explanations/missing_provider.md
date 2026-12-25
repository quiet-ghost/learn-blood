guide: effects

What: a layer you provide depends on another service that nothing provides.
Why: a layer's own needs must be met before it can run, or its calls would have nowhere to go.
Look for: both names in the message: the layer, and the service it still needs.

---
A layer is one way to carry out a service. It may need services of its own, written after
"needs" in its first line.

Wrong: "Siren.Loud" needs "Power", and the test provides only the siren.

    service Power { fn volts() -> u64; }
    service Siren { fn level() -> u64; }

    layer Siren.Loud: Siren needs { Power } {
        fn level() -> u64 { Power.volts() / 2 }
    }

    test "siren" {
        provide { Siren.Loud } { assert Siren.level() == 0 }
    }

Ways out, and what each costs:
- Give the same "provide" one more layer, which supplies what is missing: you choose it.
- Declare the service in the "needs" of the surrounding function and provide it further up.
- Use a layer that needs nothing.
