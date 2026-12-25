guide: effects

What: one `provide` supplies the same service more than once.
Why: a call to the service could not say which of the two should answer.
Look for: the names inside `provide { .. }` that belong to the same service.

---
Wrong: two layers, both ready to answer for "Bell".

    service Bell { fn ring() -> u64; }
    layer Bell.Brass: Bell { fn ring() -> u64 { 1 } }
    layer Bell.Tin: Bell { fn ring() -> u64 { 2 } }

    test "bell" {
        provide { Bell.Brass, Bell.Tin } { assert Bell.ring() == 1 }
    }

A layer whose "needs" names its own service is different: it wraps the layer before it,
and the two may stand in one "provide".

Ways out:
- Keep one of the layers.
- Use two "provide" blocks, one for each case you want to try.
- If one layer should build on the other, give it "needs" for that service.
