# Options

`Option<T>` is how Blood says that a value may be missing. It is an enum with two variants,
`.Some(value)` and `.None`, and you cannot use the value without saying what happens when there
is none.

Many languages use null, or a special number such as 0 or -1. Code that forgets to check then
runs on with a value that means nothing. Here the missing case has its own type, and forgetting
it is an error before the program runs.

## Some and None

Return `.Some(value)` or `.None`. A plain number where an `Option` is expected, or an `Option`
where a number is expected, is refused with `type_mismatch`. `.Some(0)` and `.None` are
different answers: an empty shelf, and no shelf at all. Write the dot: a bare `Some(14)` is
refused with `unbound_name`.

```blood
fn stock_of(shelf: u64) -> Option<u64> {
    match shelf {
        1 => .Some(14),
        2 => .Some(0),
        _ => .None,
    }
}

test "there is a value or there is none" {
    assert stock_of(1) == .Some(14)
    assert stock_of(2) == .Some(0)
    assert stock_of(9) == .None
}
```

## A fallback, or a test

`value ?? other` is the value, or `other` when there is none. Pick the fallback with care: a
`0` that makes the code compile can also hide that something was not found. When the two cases
need different work, use `if ... is`.

`??` binds more loosely than `==`, so put it in brackets when you compare the result.

```blood
fn shelf_note(shelf: u64) -> str {
    if stock_of(shelf) is .Some(count) {
        "$count left"
    } else {
        "no such shelf"
    }
}

test "a fallback, or a test" {
    assert (stock_of(9) ?? 5) == 5
    assert (stock_of(2) ?? 5) == 0
    assert shelf_note(1) == "14 left"
    assert shelf_note(9) == "no such shelf"
}
```

## Leaving early

`let ... else` leaves when there is no value. Its `else` block must not reach its end, or it is
refused with `let_else_falls_through`. A plain `let .Some(v) = x` with no `else` is refused
with `refutable_let`, because it says nothing about `.None`. Inside a function that returns an
`Option`, `?` does the same job by returning `.None`. In a function that returns a plain value,
`?` is refused with `type_mismatch`. In a loop, choose between `continue` (skip this one) and
`return` (give up altogether).

```blood
fn to_order(shelf: u64) -> u64 {
    let .Some(count) = stock_of(shelf) else {
        return 0
    }
    20 - count
}

fn on_both(a: u64, b: u64) -> Option<u64> {
    let first = stock_of(a)?
    let second = stock_of(b)?
    .Some(first + second)
}

test "leaving early" {
    assert to_order(1) == 6
    assert to_order(9) == 0
    assert on_both(1, 2) == .Some(14)
    assert on_both(1, 9) == .None
}
```

Read next: `blood guide language`
