# Closures

A closure is a small function written right where it is needed. Methods that filter, change and
sort lists take one, and your own functions can too.

Without them, each new question about a list would need its own loop: an empty list, a `for`,
an `if`, a `push`. Most of that is the same every time, and each copy is a chance to get it
wrong. With a closure you write only the part that differs.

## Writing one

The names before `=>` are what the closure is given, and what follows is its result. `filter`
keeps the items that answer true. `map` builds a list of the results.

```blood
fn long_words(words: Vec<str>) -> Vec<str> {
    words.filter { w => w.len() > 4 }
}

fn lengths(words: Vec<str>) -> Vec<u64> {
    words.map { w => w.len() }
}

test "keeping and changing" {
    assert long_words(["owl", "heron", "falcon"]) == ["heron", "falcon"]
    assert lengths(["owl", "heron"]) == [3, 5]
}
```

Neither changes the list it was given. Each hands back a new list, so keep what it returns.

Pick by the question you are asking. Choosing items is `filter`: its closure answers true or
false, and what you get back holds the original items. Changing items is `map`: what you get
back holds whatever the closure gave, as many as you started with, perhaps of another type.

A closure written after a method, without brackets around it, must open its `{` on the same
line as the method name.

## Using names from outside

A closure can read the names that exist where it is written.

```blood
fn passing(scores: Vec<u64>, pass_mark: u64) -> Vec<u64> {
    scores.filter { s => s >= pass_mark }
}

test "the closure sees pass_mark" {
    assert passing([40, 75, 50], 50) == [75, 50]
}
```

## Taking a closure

A parameter's type says what goes into the closure and what comes out. You can pass the closure
on to a call, but you cannot store it or return it.

```blood
fn twice(n: u64, step: u64 -> u64) -> u64 {
    step(step(n))
}

test "the same step, two times" {
    assert twice(5, { n => n * 3 }) == 45
    assert twice(5) { n => n + 1 } == 7
}
```

## Sorting

For numbers and text, `sort()` is enough. Text is ordered by its characters' codes, so every
capital letter comes before every small one.

```blood
test "sorting without a closure" {
    let names: Vec<str> = ["ibis", "Wren", "auk"]
    names.sort()
    assert names == ["Wren", "auk", "ibis"]
}
```

A struct of your own has no order until you say what it is. `a.cmp(b)` gives an ordering: less,
equal or greater. `sort_by` uses it to put the list in order, "less" first. `.then(..)`
supplies a second comparison for ties. Items that compare equal keep the order they had.

Unlike `filter` and `map`, sorting changes the list itself and gives nothing back, so
`let sorted = list.sort_by ..` does not get you a list. A function that sorts its caller's list
takes it as `mut`.

```blood
struct Racer { bib: u64, seconds: u64 }

fn finishing_order(mut racers: Vec<Racer>) -> Vec<u64> {
    racers.sort_by { a, b => a.seconds.cmp(b.seconds).then(a.bib.cmp(b.bib)) }
    racers.map { r => r.bib }
}

test "fastest first" {
    let racers: Vec<Racer> = [
        Racer { bib: 9, seconds: 70 },
        Racer { bib: 4, seconds: 65 },
        Racer { bib: 2, seconds: 70 },
    ]
    assert finishing_order(mut racers) == [4, 2, 9]
}
```

## Folding

`fold` walks a list carrying one value along. Its closure gets that value and the next item,
and returns the value to carry on with.

```blood
test "folding a list into one value" {
    let sizes: Vec<u64> = [4, 9, 2]
    let biggest: u64 = sizes.fold(0) { best, s => std.num.max(best, s) }
    assert biggest == 9
}
```

Read next: `blood guide language`
