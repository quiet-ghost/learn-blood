guide: effects

What: a `needs` list names something that is not a service.
Why: `needs` says which services a function uses. A layer is one way to supply a service.
Look for: each name inside `needs { .. }`, and how it was declared.

---
Wrong: "Bell.Brass" is a layer.

    service Bell { fn ring() -> u64; }
    layer Bell.Brass: Bell { fn ring() -> u64 { 1 } }

    fn lunch() -> u64 needs { Bell.Brass } { Bell.ring() }

Right: the function names the service, and whoever calls it picks the layer.

    fn lunch() -> u64 needs { Bell } { Bell.ring() }

    test "the bell rings once" {
        provide { Bell.Brass } { assert lunch() == 1 }
    }

Usual causes: a layer or a plain function written in "needs".

Ways out: name the service there, and keep layer names for "provide".
