# Functions

A function takes values in, works on them and gives one back. Blood asks for the type of each, so
the first line of a function says how to use it.

## Parameters and results

Each parameter is written `name: type`, with commas between them. The type of the result comes
after `->`.

```blood
fn rectangle_area(width: u64, height: u64) -> u64 {
    width * height
}

test "a call gives one value per parameter, in order" {
    assert rectangle_area(4, 3) == 12
}
```

A function with no `->` returns nothing. That value is written `()`.

## Why the types are written down

A function's first line is an agreement between the body and everyone who calls it. Blood checks
both sides against it: a call with a missing or extra value, or a value of the wrong type, is
refused, and so is a body that produces something other than the promised result. Without that,
such a mistake would surface later, somewhere else, as a strange number.

The body can use its parameters and its own locals. It can't reach a caller's locals: whatever
it needs has to be passed in.

Values are matched to parameters by position. Two parameters of the same type can be passed the
wrong way round, and Blood will not notice, so give them names that make the order clear.

## The last expression

A body can have several lines. The last expression is the result, and no keyword is needed.

```blood
fn seconds_in(hours: u64, minutes: u64) -> u64 {
    let all_minutes = hours * 60 + minutes
    all_minutes * 60
}

test "the last line is the result" {
    assert seconds_in(1, 30) == 5400
}
```

Only the last one counts. A value worked out on an earlier line and not kept with `let`, or
used in some other way, is simply dropped.

## Leaving early

`return value` ends the function at once. It is mostly used inside an `if`, which runs its block
only when the condition is true. An `if` with no `else` gives no value, so `return` is how a result
gets out of one.

```blood
fn minutes_late(arrived: u64, due: u64) -> u64 {
    if arrived <= due {
        return 0
    }
    arrived - due
}

test "nobody is less than zero minutes late" {
    assert minutes_late(55, 60) == 0
    assert minutes_late(67, 60) == 7
}
```

## A parameter is not yours to change

A plain parameter can be read but not assigned to. To work on a value step by step, copy it into
a local first. A later topic shows the `mut` parameter, for when the caller should see the change.

```blood
fn with_tip(bill: u64) -> u64 {
    let total = bill
    total += bill / 10
    total
}

test "the work is done on a local" {
    assert with_tip(50) == 55
}
```

## Functions that call functions

A call is a value, so it can be used anywhere a value can. Functions may be written in any order:
here `cube_volume` uses a function defined below it.

```blood
fn cube_volume(side: u64) -> u64 {
    square(side) * side
}

fn square(n: u64) -> u64 {
    n * n
}

test "one function built from another" {
    assert cube_volume(3) == 27
}
```

Small functions built on each other keep every rule in one place. Two copies of a rule drift
apart the first time only one of them is corrected.

Read next: `blood guide language`
