# If

`if` chooses which code runs. In Blood it can also be a value, so a choice can go straight into a
`let` or be the result of a function.

## Conditions

A condition is a `bool`: `true` or `false`. Comparisons make them: `==`, `!=`, `<`, `<=`, `>` and
`>=`. No parentheses are needed around a condition, but the braces always are.

A number is not a condition. Write `if count != 0`, not `if count`: you say what you are asking,
and Blood does not have to guess which numbers mean yes.

```blood
fn bags_to_pay_for(bags: u64) -> u64 {
    let paid = bags
    if bags > 2 {
        paid -= 1
    }
    paid
}

test "an if without else just does something or not" {
    assert bags_to_pay_for(2) == 2
    assert bags_to_pay_for(3) == 2
}
```

## A value

With an `else`, the whole `if` has a value: the last expression of the branch that ran. All the
branches give the same type.

```blood
fn parking_price(hours: u64) -> u64 {
    if hours <= 1 {
        2
    } else if hours <= 4 {
        5
    } else {
        9
    }
}

test "the first true condition wins" {
    assert parking_price(1) == 2
    assert parking_price(3) == 5
    assert parking_price(10) == 9
}
```

An `if` that is used as a value needs the `else`. Without it there would be a case with no answer,
and the program would have nothing to carry on with.

## Order in a chain

A chain of `else if` is a list of questions asked from the top, and the first yes ends it. A later
condition only sees what the earlier ones turned away. That is useful: in `parking_price` the
second branch need not say `hours > 1`. It is also the common mistake: if an early condition is
so wide that it takes everything a later one would, the later branch never runs. Blood checks
types, not this, so test the values on both sides of each limit.

## And, or, not

`&&` means both, `||` means at least one, and `!` turns `true` into `false` and back. When you mix
`&&` and `||`, use parentheses to say what belongs together.

```blood
fn needs_coat(degrees: u64, raining: bool, driving: bool) -> bool {
    !driving && (degrees < 12 || raining)
}

test "combining conditions" {
    assert needs_coat(5, false, false)
    assert needs_coat(20, true, false)
    assert !needs_coat(5, true, true)
}
```

## The left side guards the right

The right side of `&&` and `||` is only run when the left side has not already settled the answer.
So a check on the left can protect an operation on the right that would otherwise trap, such as
a division by zero. Swap the two and the protection is gone.

```blood
fn fits_evenly(people: u64, tables: u64) -> bool {
    tables != 0 && people % tables == 0
}

test "the left side protects the right" {
    assert !fits_evenly(12, 0)
    assert fits_evenly(12, 4)
}
```

Read next: `blood guide language`
