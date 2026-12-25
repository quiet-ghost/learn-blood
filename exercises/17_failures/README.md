# Failures

A function that cannot always give an answer says so in its signature. Its callers then have to
say what happens when it fails, so no error is passed over by accident.

The other choices are worse. A made-up answer such as 0 looks like a real one, and the mistake
travels on until something far away goes wrong. A trap, such as a subtraction below zero, stops
everything: no caller can catch it. A failure is a named problem that the caller can act on.

## fails and fail

Errors are ordinary types: a struct, or an enum with a variant for each. `fails` lists the
types a function may fail with, and `fail` stops it there.

```blood
@derive(Copy, Eq, Show)
enum RideError { Closed, TooShort { by: u64 } }

fn board(height: u64, open: bool) -> u64 fails { RideError } {
    if !open { fail RideError.Closed }
    if height < 120 { fail RideError.TooShort { by: 120 - height } }
    4
}
```

Every error that can leave the function must be in the list, including one that only comes from
a call inside it.

## Passing it on, or using a default

`?` passes a failure on to your own caller. `??` swaps it for another value. `??` takes all
that follows it, so put brackets around it before comparing.

`?` is right when your caller is better placed to decide. `??` is right when every failure
really can be answered the same way. It hides which one happened, so don't reach for it just to
silence a message.

```blood
fn both_board(first: u64, second: u64) -> u64 fails { RideError } {
    board(first, true)? + board(second, true)?
}

test "passing on and defaulting" {
    assert both_board(130, 150)? == 8
    assert (both_board(130, 100) ?? 0) == 0
}
```

## try and catch

`catch` has one arm for each way the block can fail. An arm names the enum in full, and can use
the data in the error.

```blood
fn sign(height: u64) -> str {
    try {
        let tokens = board(height, true)?
        "Pay $tokens tokens"
    } catch {
        RideError.Closed => "Closed today",
        RideError.TooShort { by } => "Grow $by cm",
    }
}

test "what the sign says" {
    assert sign(140) == "Pay 4 tokens"
    assert sign(110) == "Grow 10 cm"
}
```

The arms must cover every failure the block can have, so a forgotten case is found before the
program runs. A last arm `_ => ..` covers whatever is left, including variants added later that
you never thought about. Name the errors you expect.

An arm can also `fail` with a different error, which keeps one part's errors from leaking into
the next. Standard errors are named by their path, such as `std.Malformed`.

## A failure as a value

`try` in front of a call gives a `Result`: `.Ok(value)` or `.Err(error)`.

```blood
test "keeping the outcome" {
    assert (try board(150, true)) == .Ok(4)
    assert (try board(150, false)) == .Err(.Closed)
}
```

## defer and errdefer

A failure leaves at once, so tidying up written at the bottom of a function is skipped.
`defer` runs an action when the block it is written in is left, however that happens.
`errdefer` runs it only if a failure leaves that block. In a function's outermost block,
leaving the block means leaving the function. Actions run in the reverse of the order they were
set up.

Write them straight after the step they belong to. An exit that happens before that line does
not run them. A trap skips them altogether.

```blood
fn ride(mut log: Vec<str>, height: u64) fails { RideError } {
    log.push("locker taken")
    errdefer log.push("locker refunded")
    log.push("gate open")
    defer log.push("gate shut")
    let _ = board(height, true)?
}

test "what gets undone" {
    let fine: Vec<str> = []
    ride(mut fine, 150)?
    assert fine == ["locker taken", "gate open", "gate shut"]

    let short: Vec<str> = []
    let failed = (try ride(mut short, 90)) is .Err(_)
    assert failed
    assert short == ["locker taken", "gate open", "gate shut", "locker refunded"]
}
```

In a loop or an `if`, the block is the loop body or the branch:

```blood
test "defer belongs to its block" {
    let log: Vec<str> = []
    for round in 1..=2 {
        defer log.push("end $round")
        log.push("start $round")
    }
    log.push("done")
    assert log == ["start 1", "end 1", "start 2", "end 2", "done"]
}
```

So an `errdefer` inside a loop body covers only the round it is in. Once a round has finished,
a failure in a later one does not undo it.

Read next: `blood guide effects`
