# Numbers

Blood has several number types and keeps them apart. It would rather refuse a file or stop a
program than let arithmetic hand back a number that is quietly wrong.

## The types

`u8`, `u16`, `u32` and `u64` are whole numbers from zero up. `i8`, `i16`, `i32` and `i64` can also
be negative. `f32` and `f64` can have a fraction. The digits in the name are the size in bits: more
bits, more room.

Both sides of `+`, `-`, `*` or `/` have the same type. A suffix gives a number in the code its
type, and `std.u8.MAX` is the largest value a type holds.

```blood
test "types and suffixes" {
    let small = 200u8
    let change: i64 = -4
    assert small < std.u8.MAX
    assert std.u8.MAX == 255
    assert change + 10 == 6
}
```

Nothing is converted behind your back. If two types meet, Blood refuses the file and you decide
which one gives way.

## Converting

`.to_u64()`, `.to_f64()` and their relatives give a number as another type. Read these with care:
a conversion never stops the program, even when the new type can't hold the value.

A whole number that doesn't fit wraps around: it keeps its low bits. A negative number turned
into an unsigned type becomes a huge one. A fraction turned into a whole number loses the
fraction, and stops at the lowest or highest value of the type if it is beyond it.

```blood
test "conversions that lose something" {
    let big: u64 = 300
    assert big.to_u8() == 44
    let below: i64 = -4
    assert below.to_u64() == 18446744073709551612
    let price: f64 = 9.75
    assert price.to_u64() == 9
}
```

Going from a smaller unsigned type to a larger one is always safe.

## Division

Whole numbers divide to a whole number, and `%` gives the remainder. Dividing a whole number by
zero is a trap, `division_by_zero`.

```blood
test "whole and fractional division" {
    let cakes: u64 = 17
    assert cakes / 5 == 3
    assert cakes % 5 == 2
    assert cakes.to_f64() / 5.0 == 3.4
}
```

The order matters: `cakes / 5 * 5` is 15, not 17, because the remainder is gone after the `/`.

## Fractions are approximate

An `f64` stores most decimal fractions only nearly. Count money and other exact amounts in whole
numbers of the smallest unit, such as cents.

```blood
test "a tenth and two tenths" {
    let tenth: f64 = 0.1
    assert tenth + 0.2 != 0.3
}
```

## Overflow

`+`, `-` and `*` are checked. A result that does not fit its type stops the program with the trap
`integer_overflow`, and that includes going below zero in an unsigned type. Carrying on with a
wrapped number would spoil whatever is built on it, far from the line at fault.

```text
let empty: u32 = 0
let left = empty - 1        // trap: integer_overflow
```

The usual surprise is a subtraction of unsigned numbers. Ask which is larger first:

```blood
fn seats_left(seats: u32, booked: u32) -> u32 {
    if booked >= seats {
        return 0
    }
    seats - booked
}

test "never fewer than no seats" {
    assert seats_left(10, 4) == 6
    assert seats_left(10, 12) == 0
}
```

## Choosing what happens at the limit

When reaching the limit is expected, say so.

```blood
test "wrapping, saturating and clamping" {
    let high: u8 = 250
    assert high.wrapping_add(10) == 4
    assert high.saturating_add(10) == 255

    let score: u64 = 130
    assert std.num.min(score, 100) == 100
    assert std.num.max(score, 100) == 130
    assert std.num.clamp(score, 0, 100) == 100
}
```

Read next: `blood guide traps`
