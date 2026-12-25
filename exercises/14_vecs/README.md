# Vectors

`Vec<T>` is a list that can grow. It holds values of one type, side by side and in order, and it
owns them. Use one when you only learn while running how many items there will be. Its memory
is freed with it, so you never size or free anything by hand.

## Building and reading

An empty `[]` needs a written type, here `Vec<str>`. Positions count from 0, so the last item
is at `len() - 1` and position `len()` does not exist.

```blood
test "a list grows at the end" {
    let queue: Vec<str> = []
    queue.push("Noor")
    queue.push("Ben")
    assert queue.len() == 2
    assert queue[0] == "Noor"
    assert queue[queue.len() - 1] == "Ben"
}
```

## Positions that may not exist

`v[i]` stops the program with `bounds_check` when there is no position `i`. `get_view` returns
an `Option` instead, holding a view of the item. `get_cloned` holds a copy of the item, which is
handy for a number with a fallback.

Blood checks every index. Without that check, position 5 of a list of two would hand you
whatever happens to lie after it, and the program would carry on with nonsense. Use `[]` when
your own code guarantees the position, and `get_view` when it comes from somewhere else: a
user, a file, a calculation that might be off by one.

On an empty list even `v[v.len() - 1]` fails: `len()` is unsigned, so 0 minus 1 traps.

```blood
test "asking for a position that may be missing" {
    let doors: Vec<u64> = [101, 102]
    assert doors.get_view(1) is .Some(_)
    assert doors.get_view(2) is .None
    assert (doors.get_cloned(2) ?? 0) == 0
}
```

## Loops

`for x in xs` reads each item. `for x in mut xs` changes the items where they are. A plain
loop only lends each item, so reading a list can't alter it by accident, and there is no
position to get wrong.

```blood
test "read, then change" {
    let weights: Vec<u64> = [3, 4]
    let total: u64 = 0
    for weight in weights {
        total += weight
    }
    assert total == 7

    for weight in mut weights {
        weight += 1
    }
    assert weights[0] == 4
    assert weights[1] == 5
}
```

## Slices

A slice, written `[T]`, is a view of items lying side by side. A function that takes one accepts a
whole `Vec` or a part of it, and copies nothing.

A parameter of type `Vec<T>` refuses a slice with `type_mismatch`, so take `[T]` when the
function only reads. A range that reaches past the end traps, just as a bad index does.

```blood
fn count_long(seconds: [u64]) -> u64 {
    let found: u64 = 0
    for s in seconds {
        if s > 180 {
            found += 1
        }
    }
    found
}

test "a whole list and parts of it" {
    let tracks: Vec<u64> = [200, 150, 240]
    assert count_long(tracks) == 2
    assert count_long(tracks[1..]) == 1
    assert count_long(tracks[..1]) == 1
}
```

## Comprehensions

A comprehension builds a new list from another sequence. An `if` at the end keeps only some.
It says what the new list contains, with no empty list to set up and no `push` to forget. The
list it reads from stays as it was.

```blood
test "new lists from old" {
    let evens: Vec<u64> = [n * 2 for n in 1..=3]
    assert evens.len() == 3
    assert evens[2] == 6

    let big: Vec<u64> = [n for n in evens if n > 2]
    assert big.len() == 2
}
```

## Growing while looking

`v[i]` on a list of text or structs can be a view into the list. A `push` may move all the
items to a bigger piece of memory, so Blood refuses it while such a view is still in use:

```text
let first = names[0]
names.push("Ben")                // live_view
assert first == "Ada"
```

A `for` loop over a list borrows it too, so a `push` to that list inside the loop is refused
with `aliased_loop_source`. Collect the new items in another list and add them afterwards.

Finish with the view before you push, or clone the item you want to keep:

```blood
test "keep a copy, then grow" {
    let names: Vec<str> = ["Ada"]
    let first = names[0].clone()
    names.push("Ben")
    assert first == "Ada"
    assert names.len() == 2
}
```

Read next: `blood guide std`
