# Variables

A variable is a name for a value. Names let you work something out once, use it many times and
say what each number is for. Blood checks every value's type, often without you writing it.

## let

`let` introduces a name and gives it a value: there is no `let` without one. The name exists
from that line downwards, so no line can read a value that has not been made yet.

```blood
fn floor_area() -> u64 {
    let width = 4
    let height = 3
    width * height
}

test "names stand for values" {
    assert floor_area() == 12
}
```

Using a name above its `let` is refused with `unbound_name`:

```text
let area = width * width      // refused: there is no width yet
let width = 4
```

A name made inside `{ }` is gone after the closing brace, and a misspelt name is a name that
was never made. Both get the same error.

Writing `let` again does not change the old name. It makes a new one that hides it. Inside
braces the new name ends at the closing brace, and the old value is still there:

```blood
test "a second let is a second name" {
    let count: u64 = 1
    if count == 1 {
        let count: u64 = 9
        assert count == 9
    }
    assert count == 1
}
```

To change a value, leave `let` off.

## Changing a value

A name made with `let` can be given a new value. You do not mark it in any way: no `mut`, no
`var`. `=` replaces the value. `+=`, `-=`, `*=` and `/=` start from the old one.

```blood
fn lives_left() -> u64 {
    let lives = 3
    lives -= 1
    lives += 5
    lives *= 2
    lives
}

test "each step changes the same name" {
    assert lives_left() == 14
}
```

Lines run from top to bottom. A name holds the value it was last given, not the sum that
produced it, so changing `price` later does not update `total`:

```blood
test "a name holds a value, not a formula" {
    let price: u64 = 5
    let total = price * 2
    price = 100
    assert total == 10
}
```

Parameters are different. By default a function may only read what it is given, so writing to
a parameter is refused with `cannot_mutate_immutable_borrow`. Start a name of your own from it:

```blood
fn after_bonus(points: u64) -> u64 {
    let score = points
    score += 10
    score
}

test "the new name changes, the caller's number does not" {
    let mine: u64 = 5
    assert after_bonus(mine) == 15
    assert mine == 5
}
```

## Types

`u8`, `u16`, `u32` and `u64` are whole numbers from zero up. They differ in how large they can
be: a `u8` stops at 255, and a `u64` holds very large numbers. Arithmetic that goes past either
end stops the program rather than giving a wrong number. A type is written after the name:

```blood
test "a name with a written type" {
    let age: u8 = 30
    let steps: u64 = 8000
    assert age == 30
    assert steps + steps == 16000
}
```

A number in the code takes its type from how it is used. `floor_area` needs no types inside
it, because its result is declared as `u64`. When nothing fixes the type, Blood does not pick a
limit for you: it refuses the code with `untyped_literal`, and one written type settles it.

A name keeps its type for good. A new value must be of the same kind:

```text
let count: u64 = 1
count = "two"                 // refused: type_mismatch
```

## Constants

A bare `4` in the middle of a sum does not say what it counts, and the same number copied into
five places has to be changed in five places. A `const` gives it one name and one home. It is
written outside any function, every function can see it, it can never be given a new value,
and its type must be written. By convention its name is in capitals.

```blood
const WHEELS_PER_CAR: u64 = 4

fn wheels(cars: u64) -> u64 {
    cars * WHEELS_PER_CAR
}

test "wheels in a car park" {
    assert wheels(3) == 12
    assert wheels(0) == 0
}
```

Read next: `blood guide language`
