# Testing

`test` blocks are part of the language. A green test only says that nothing it asked about went
wrong, so this topic is about asking more, and about rules that Blood checks for you.

## Edges and failures

Mistakes gather at limits (`<` for `<=`), so assert on both sides of each. `try` turns a failure
into a value you can check: name the variant, since `.Err(_)` accepts any refusal at all.

```blood
@derive(Copy, Eq, Show)
enum Jam { NoPaper, Stuck }

fn print_pages(pages: u64, tray: u64) -> u64 fails { Jam } {
    // `fail .NoPaper` is short for `fail Jam.NoPaper`.
    if tray == 0 { fail .NoPaper }
    if pages > tray { fail .Stuck }
    tray - pages
}

test "the tray at its limits" {
    assert print_pages(5, 5)? == 0
    assert (try print_pages(6, 5)) is .Err(.Stuck)
    assert (try print_pages(1, 0)) is .Err(.NoPaper)
}

// Careful with `??` in a test: both of these pass, though the second call was refused.
test "a fallback can hide a failure" {
    assert (print_pages(5, 5) ?? 0) == 0
    assert (print_pages(6, 5) ?? 0) == 0
}
```

## Seeded tests

A test with a `seed` parameter runs with the seeds 0 to 7, the same eight every time. Build
inputs that reach the awkward cases: `seed * 100` never leaves a remainder when divided by 100.
Assert a rule about the answer. Repeating the code's own formula only repeats its mistakes.

```blood
fn to_pence(pounds: u64) -> u64 {
    pounds * 100
}

test "whole pounds stay whole" (seed: u64) {
    assert to_pence(seed * 13) % 100 == 0
}
```

## Property tests

The `verify` package makes up inputs and checks a rule on each. When the rule breaks, it
shrinks the input, and `t.show` puts it in the message. It finds cases you would not write by
hand, but only as far as the rule goes: "not longer than the input" is true of a function that
returns nothing.

```blood
test "halving never grows a number" {
    verify.property(seed: 3, trials: 100) { mut t =>
        let n = t.pick(10_000)
        t.show("n", n)
        n / 2 <= n
    }
}
```

## Contracts and refined types

`requires` is the caller's duty and `ensures` the function's promise. A `type` with `where`
puts a rule on a value itself. A broken rule stops the program, so these are for mistakes in
the code. Input that may well be wrong gets `.check`, an `Option` or a failure instead.

```blood
fn pay_less(price: u64, off: u64) -> u64
    requires off <= price
    ensures { paid => paid <= price }
{
    price - off
}

type Stars = u64 where self >= 1 && self <= 5

test "contracts and rules" {
    assert pay_less(100, 30) == 70
    assert Stars.check(4) is .Some(_)
    assert Stars.check(9) is .None
}
```

## Model checking

Some bugs need a certain order of steps. Describe a machine and `explore` visits every state it
can reach, checking the rules you put in `check`. The model below has none of its own, so it
asks only that no state is a dead end. `try_explore` returns the verdict and asserts nothing:
a test that ignores it passes whatever was found.

```blood
@derive(Copy, Eq, Hash, Show)
enum Gate { Locked, Open }

@derive(Copy, Eq, Show)
enum Touch { Coin, Push }

@derive(Copy)
struct GateModel {}

impl verify.Model<Gate, Touch> for GateModel {
    fn init(_m: Self, mut out: Vec<Gate>) {
        out.push(.Locked)
    }
    fn actions(_m: Self, _s: Gate, mut out: Vec<Touch>) {
        out.push(.Coin)
        out.push(.Push)
    }
    fn step(_m: Self, s: Gate, a: Touch) -> Option<Gate> {
        match (s, a) {
            (.Locked, .Coin) => .Some(.Open),
            (.Open, .Push) => .Some(.Locked),
            _ => .None,
        }
    }
}

test "the gate never gets stuck" {
    let checker = verify.spec<GateModel, Gate, Touch>(GateModel {})
    let _ = checker.explore(.{ name: "gate", deadlock: true })
}
```

Read next: `blood guide testing`
