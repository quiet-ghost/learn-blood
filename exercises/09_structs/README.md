# Structs

A struct keeps related values together under one name, so that they travel as one value and
each has a label. Without one, related numbers are passed around one by one, and nothing stops
two of them being swapped.

## Fields and defaults

Blood checks every field name and type where a struct is built and where it is read. A field
without a default has to be given, so a value is never half filled in: leaving it out is
refused with `missing_struct_field`. A default covers the usual case, and lets a field be added
without editing every place that builds the struct.

```blood
struct Plant {
    name: str
    waterings: u64 = 0
    days_between: u64 = 7
}

test "building and reading" {
    let fern = Plant { name: "fern", days_between: 3 }
    assert fern.name == "fern"
    assert fern.days_between == 3
    assert fern.waterings == 0
}
```

## Methods and constructors

A function named `Type.name` belongs to the type. With a value of the type as its first
parameter it is called with a dot. Without one it is called on the type's name. Put `mut`
before the parameter when the method changes the value.

Only the name makes a method. `fn per_month(plant: Plant)` is a plain function, and
`fern.per_month()` is then refused with `dot_call`. Without `mut`, writing to a field of a
parameter is refused with `cannot_mutate_immutable_borrow`: a signature without `mut` promises
that your value comes back unchanged.

```blood
fn Plant.cactus() -> Plant {
    Plant { name: "cactus", days_between: 30 }
}

fn Plant.per_month(plant: Plant) -> u64 {
    30 / plant.days_between
}

fn Plant.water(mut plant: Plant) {
    plant.waterings += 1
}

test "methods" {
    let spike = Plant.cactus()
    assert spike.per_month() == 1
    spike.water()
    assert spike.waterings == 1
}
```

## Copying with changes

`..old` takes every field you do not name from another value. Leave it out and fields with
defaults silently get them, which compiles and is easy to miss. Use `..old` here on structs
made of numbers and `bool`s. Fields such as text are moved out of the old value, which the
ownership topic explains.

```blood
struct Screen {
    width: u64 = 80
    height: u64 = 24
}

test "copying with changes" {
    let small = Screen { height: 20 }
    let wide = Screen { width: 120, ..small }
    assert wide.width == 120 && wide.height == 20
    assert small.width == 80
}
```

## Tuples

A tuple groups values without naming them. It suits a function with two results, taken apart at
once. The parts have positions only, so `let (high, low) = ...` in the wrong order compiles.
When the values travel further, declare a struct.

```blood
fn in_order(a: u64, b: u64) -> (u64, u64) {
    if a < b { (a, b) } else { (b, a) }
}

test "tuples" {
    let (low, high) = in_order(9, 4)
    assert low == 4 && high == 9
    assert in_order(1, 2).1 == 2
}
```

Read next: `blood guide language`
