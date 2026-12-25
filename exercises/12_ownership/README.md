# Ownership

Every value in Blood has one owner, and its memory is freed exactly once. Blood checks this before
the program runs, so there is no garbage collector and no freeing by hand. It refuses code that
could read memory after it is gone, or change something while you are looking at it.

Without these rules two names could both believe they own the same text. One frees it, and the
other reads whatever is put there next, or frees it a second time. Such bugs tend to show up
far from the line that caused them. Here the line that would cause one is refused.

## Borrowing

A plain parameter borrows: the function reads, and the caller keeps the value. `mut` lets the
function change it, and is written on the parameter and at the call. So a call without a
marking is a promise: what you pass in comes back as it was.

Because a borrower does not own the value, it can't give it away either, for instance by
storing it in a struct that outlives the call. That is `moved_read_param`.

```blood
struct Song {
    title: str,
    plays: u64,
}

fn describe(song: Song) -> str {
    "${song.title} (${song.plays})"
}

fn play(mut song: Song) {
    song.plays += 1
}

test "read it, then change it" {
    let song = Song { title: "Blue", plays: 3 }
    assert describe(song) == "Blue (3)"
    play(mut song)
    assert song.plays == 4
}
```

## Handing over, and making two

`move` gives a value away, and the old name holds nothing afterwards. `.clone()` makes a second
value with its own owner. A small struct of numbers can be marked `@derive(Copy)`, and is then
copied like a number.

The three answer different questions. `move`: who owns it from now on? `.clone()`: do two
owners each need their own, to keep or change? `Copy`: is it so small and plain that handing
it on should never give it up?

```blood
fn keep(move song: Song) -> Song {
    song
}

@derive(Copy)
struct Volume {
    left: u8,
    right: u8,
}

test "one owner, or two values" {
    let original = Song { title: "Blue", plays: 3 }
    let cover = original.clone()
    let kept = keep(move cover)
    kept.plays = 0
    assert original.plays == 3

    let loud = Volume { left: 9, right: 9 }
    let quiet = loud
    quiet.left = 1
    assert loud.left == 9
}
```

## Views

A view looks at a value where it lies, without copying it. While the view is still in use, the
value cannot be changed. With a struct that is not `Copy`, `let b = a` makes a view and not a
second struct, if `a` is used again.

The reason is that text which grows may move to a bigger piece of memory. A view made before
would still point at the old one. Blood counts a view as in use up to the last line that
reads it, so often it is enough to do the reading first and the writing after.

A function can return a view of what it borrowed. Text it has just built must be returned as
`str`, because its owner ends with the function. A view of it would be `view_escapes`.

```blood
fn first_word(line: str) -> view str {
    line[0..4]
}

fn heading(line: str) -> str {
    "== $line =="
}

test "a view ends at its last use" {
    let line = "side A"
    assert first_word(line) == "side"
    assert heading(line) == "== side A =="
    line.push(", track 1")
    assert line == "side A, track 1"
}
```

## Values that must be used

A `linear` value can be neither copied nor forgotten. Some function has to take it apart.

```blood
linear struct BoardingPass {
    gate: u64,
}

fn board(move pass: BoardingPass) -> u64 {
    let BoardingPass { gate } = move pass
    gate
}

test "a pass is used once" {
    assert board(BoardingPass { gate: 4 }) == 4
}
```

## Common mistakes

Blood's messages often suggest `.clone()`. It usually works, and it is not always what you
want. Ask first whether two owners are needed. To read a value, lend it. To hand it to its
one next owner, move it. If you only need its length or a number in it, read that before the
move.

A clone is a separate value, so a change to it never reaches the original:

```blood
fn plays_after_one_more(song: Song) -> u64 {
    let mine = song.clone()
    mine.plays += 1
    mine.plays
}

test "the clone changed, the original did not" {
    let song = Song { title: "Blue", plays: 3 }
    assert plays_after_one_more(song) == 4
    assert song.plays == 3
}
```

Moving a value and then reading the old name is `use_after_move`. The note under the message
shows where it was moved: look there first.

```text
let kept = keep(move cover)
assert cover.plays == 3          // cover holds nothing now
```

Read next: `blood guide ownership`
