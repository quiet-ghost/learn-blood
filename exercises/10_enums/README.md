# Enums

An enum is a type whose value is exactly one of a fixed list of variants. `match` handles each
of them, and Blood checks that none is forgotten. Compare that with keeping a state in a number
or in text: a misspelled or impossible value is then just another value, and nothing notices.

## Variants and match

`@derive(Copy, Eq, Show)` lets values be copied, compared with `==` and written into text with
`"$light"`. (A failed `assert` on two enum values does not print them.) Without `Eq`, comparing
with `==` is refused with `trait_impl`.

Every variant needs an arm, or the `match` is refused with `non_exhaustive_match`. When you add
a variant, that error lists the places to update. A `_` arm matches everything left, including
variants you add next month, so use it only when that is what you want.

```blood
@derive(Copy, Eq, Show)
enum Light { Red, Amber, Green }

fn next_light(light: Light) -> Light {
    match light {
        .Red => .Green,
        .Green => .Amber,
        .Amber => .Red,
    }
}

test "the lights go round" {
    assert next_light(.Red) == .Green
    assert next_light(next_light(.Green)) == .Red
    let amber: Light = .Amber
    assert "$amber" == "Light.Amber"
}
```

## Variants with data

Each variant holds only what its case needs. The names exist only inside the arm that matched,
so a `.Dot` has no width that could be read by mistake.

```blood
@derive(Copy, Eq, Show)
enum Shape {
    Dot,
    Square(u64),
    Rect { width: u64, height: u64 },
}

fn cells(shape: Shape) -> u64 {
    match shape {
        .Dot => 1,
        .Square(side) => side * side,
        .Rect { width, height } => width * height,
    }
}

test "each variant carries its own values" {
    assert cells(.Dot) == 1
    assert cells(Shape.Square(3)) == 9
    assert cells(Shape.Rect { width: 4, height: 2 }) == 8
}
```

## is, `|` and guards

`is` asks a yes-or-no question about the variant, and `|` means "or". A guard adds a condition
to an arm. Arms are tried from the top and the first that fits wins, so put the narrow cases
above the broad ones. Blood refuses an arm that can never be reached, such as one below `_`
(`unreachable_match_arm`), but it can't tell when two arms that overlap are in the wrong order.
A guarded arm may not fire, so it doesn't count towards covering every case.

```blood
fn must_slow(light: Light) -> bool {
    light is .Red | .Amber
}

fn wait_seconds(light: Light, cars: u64) -> u64 {
    match light {
        .Red | .Amber => 30,
        .Green if cars > 5 => 10,
        _ => 0,
    }
}

test "tests, alternatives and guards" {
    assert must_slow(.Amber)
    assert !must_slow(.Green)
    assert wait_seconds(.Green, 8) == 10
    assert wait_seconds(.Green, 2) == 0
}
```

## Matching a pair

A state machine has a current state and an event, and matching both at once puts every rule in
one table.

```blood
@derive(Copy, Eq, Show)
enum Door { Open, Closed, Locked }

@derive(Copy)
enum Touch { Push, Key }

fn after(door: Door, touch: Touch) -> Door {
    match (door, touch) {
        (.Closed, .Push) => .Open,
        (.Open, .Push) => .Closed,
        (.Closed, .Key) => .Locked,
        (.Locked, .Key) => .Closed,
        _ => door,
    }
}

test "a door as a state machine" {
    assert after(.Closed, .Push) == .Open
    assert after(.Locked, .Push) == .Locked
}
```

Read next: `blood guide language`
