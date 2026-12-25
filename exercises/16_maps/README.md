# Maps and sets

A `Map` finds a value by its key: a price by a name, a score by a player. A `Set` holds values
with no repeats.

With only a `Vec` you would keep names and prices side by side, search the names one by one,
and hope the two lists never got out of step. A map keeps each pair together and goes to it
directly.

## Putting in and looking up

The types of the keys and values are written between `<` and `>`.

```blood
test "putting in and looking up" {
    let stock: Map<str, u64> = Map.new()
    stock.insert("eggs", 12)
    stock.insert("milk", 2)
    assert stock.len() == 2
    assert stock.contains("eggs")
    assert !stock.contains("jam")
}
```

The map owns its keys and values. To put in text that you have only borrowed, such as a
parameter, insert a copy: `name.clone()`.

## A key may be missing

`get_view` answers with an `Option`: `.Some(value)` or `.None`. It lends you the value where it
is, so nothing is copied out of the map. A borrowed number is written `view u64`, and `??` or
`if`/`else` will not mix it with a plain `u64`: take it out with `let ... else` first.

```blood
fn shelf_label(stock: Map<str, u64>, item: str) -> str {
    if stock.get_view(item) is .Some(count) {
        "$item: $count"
    } else {
        "$item: not sold here"
    }
}

test "labels" {
    let stock: Map<str, u64> = Map.new()
    stock.insert("tea", 4)
    assert shelf_label(stock, "tea") == "tea: 4"
    assert shelf_label(stock, "soap") == "soap: not sold here"
}
```

A view looks into the map, so the map can't be changed while you still mean to use one. An
insert might move the value you are looking at:

```text
let .Some(first) = names.get_view(1) else { return }
names.insert(2, "Grace")        // refused: live_view
assert first == "Ada"
```

Use the view before the change, or keep your own copy with `first.to_owned()`. Here
`first.clone()` is not enough: a clone of a view still looks into the map.

## One value per key

A second `insert` under the same key replaces the value. Nothing warns you, so a program that
means "add to it" and only inserts is quietly wrong: it has to read the old value first.

```blood
test "a second insert replaces" {
    let ovens: Map<str, u64> = Map.new()
    ovens.insert("top", 180)
    ovens.insert("top", 200)
    assert ovens.len() == 1
    assert ovens.get_view("top") is .Some(degrees) && degrees == 200
}
```

## Sets

`insert` answers `true` when the value is new to the set, and `false` when it was there
already.

```blood
test "a set keeps one of each" {
    let tags: Set<str> = Set.new()
    assert tags.insert("red")
    assert tags.insert("blue")
    assert !tags.insert("red")
    assert tags.len() == 2
    assert tags.contains("blue")
}
```

## Walking a map

`for_each` hands each key and value to a closure. They come in the order the keys were first
inserted, as long as nothing has been removed.

```blood
fn items_in_total(stock: Map<str, u64>) -> u64 {
    let total: u64 = 0
    stock.for_each { _item, count => total += count }
    total
}

test "adding up the shelves" {
    let stock: Map<str, u64> = Map.new()
    stock.insert("tea", 4)
    stock.insert("rice", 9)
    assert items_in_total(stock) == 13
}
```

The `_` in front of `_item` says that the key is not used.

## Removing changes the order

To stay fast, `remove` fills the gap with the last entry. `shift_remove` moves everything after
the gap up by one instead, which costs more and keeps the order.

```blood
fn order_of(seats: Map<str, u64>) -> str {
    let order: str = ""
    seats.for_each { name, _seat => order.push(name) }
    order
}

test "remove and shift_remove" {
    let quick: Map<str, u64> = Map.new()
    quick.insert("a", 1)
    quick.insert("b", 2)
    quick.insert("c", 3)
    let _ = quick.remove("a")
    assert order_of(quick) == "cb"

    let steady: Map<str, u64> = Map.new()
    steady.insert("a", 1)
    steady.insert("b", 2)
    steady.insert("c", 3)
    let _ = steady.shift_remove("a")
    assert order_of(steady) == "bc"
}
```

If the order matters to whoever reads the result, sort it rather than rely on how it was built.

Read next: `blood guide std`
