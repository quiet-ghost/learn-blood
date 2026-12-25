# Loops

Blood has three loops: `for` to go through a range, `while` to repeat as long as something holds,
and `loop` to carry values from one round to the next.

## for

`a..b` runs from `a` up to but not including `b`. `a..=b` includes `b`. A range that starts past its
end has no numbers in it, so the loop runs no rounds at all. It does not count downwards.

```blood
fn factorial(n: u64) -> u64 {
    let product: u64 = 1
    for i in 1..=n {
        product *= i
    }
    product
}

test "a for loop over a range" {
    assert factorial(5) == 120
    assert factorial(0) == 1
}
```

Use `for` when you know the numbers in advance: there is no counter to forget to move on. Being
one round short or one over is the usual mistake, so test a small input you can check by hand,
and the empty one.

## while

```blood
fn years_to_double(start: u64, yearly: u64) -> u64 {
    let savings = start
    let years = 0
    while savings < start * 2 {
        savings += yearly
        years += 1
    }
    years
}

test "a while loop with a condition" {
    assert years_to_double(100, 30) == 4
}
```

Something in the body has to bring the condition closer to false. If nothing does, as here with
`yearly` at 0, the loop never ends, and Blood accepts it all the same.

## break and continue

In any loop, `break` leaves it and `continue` goes to the next round.

```blood
fn first_multiple(of: u64, above: u64) -> u64 {
    let n = above
    while true {
        n += 1
        if n % of != 0 {
            continue
        }
        break
    }
    n
}

test "continue tries again and break stops" {
    assert first_multiple(7, 20) == 21
}
```

`continue` skips everything below it, including the line that moves the loop along. Put that line
above, or the same round repeats for ever.

## loop with state

A `loop` can list the values that change, each with a type and a start. Every path through the
body ends in `continue(..)`, which gives all of them their next values, or in `break value`, which
ends the loop with a result.

```blood
fn halvings(n: u64) -> u64 {
    loop (left: u64 = n, count: u64 = 0) {
        if left <= 1 {
            break count
        }
        continue(left / 2, count + 1)
    }
}

test "a loop that carries two values" {
    assert halvings(8) == 3
    assert halvings(1) == 0
}
```

Listing the values at the top shows what each round hands to the next. Blood refuses a
`continue` with too few or too many values, and a `loop` with no way out. It can't tell that two
values of the same type are in the wrong order: pass them in the order they were listed.

Read next: `blood guide language`
