guide: effects

What: layers in a `provide` need each other in a circle, so none can be set up first.
Why: a layer can start only after what it needs is there.
Look for: the `needs { .. }` of each layer named in the `provide`.

---
Wrong: the siren needs power, and this power needs the siren.

    service Power { fn volts() -> u64; }
    service Siren { fn level() -> u64; }

    layer Siren.Loud: Siren needs { Power } { fn level() -> u64 { Power.volts() } }
    layer Power.Wind: Power needs { Siren } { fn volts() -> u64 { Siren.level() } }

    test "siren" {
        provide { Siren.Loud, Power.Wind } { assert Siren.level() == 0 }
    }

Ways out:
- Break one link: use a layer that does not need the other service.
- Pass the value a layer needs as a parameter of the layer.
- Move what both need into a third service that needs neither.
