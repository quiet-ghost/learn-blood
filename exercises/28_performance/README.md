# Performance

A Blood program that is correct can still spend its time copying. A copy never changes an
answer, so tests pass and the cost shows only when the data grows. This topic is about seeing
those copies, avoiding them, and saying when arithmetic is allowed to wrap.

## Copies that hide in a call

`get` on a `Vec` or a `Map` returns a value of your own, which means a copy of what is stored.
Copying a long `str` or a `Vec` needs new heap memory and takes longer the bigger it is, all
of it wasted if you only wanted to look. `get_view` lends the stored value instead, and so do
`items[i]` and `for item in items`.

```blood
fn starts_with_doctor(guests: Vec<str>) -> bool {
    if guests.get_view(0) is .Some(guest) { guest.starts_with("Dr ") } else { false }
}

test "the first guest is read where it is" {
    assert starts_with_doctor(["Dr Adaeze Nwachukwu-Lindqvist", "Sam"])
    assert !starts_with_doctor([])
}
```

## Budgets

`@budget` puts a limit on a function and on everything it calls. Going over it is a trap, so a
test fails the moment a copy creeps back in. It is usual to put the budget on a small private
function that only the test uses.

```blood
fn longest_name(guests: Vec<str>) -> u64 {
    let longest: u64 = 0
    for guest in guests {
        if guest.len() > longest { longest = guest.len() }
    }
    longest
}

@budget(max_heap_allocs: 0)
priv fn longest_on_a_budget(guests: Vec<str>) -> u64 {
    longest_name(guests)
}

test "measuring names takes no memory" {
    assert longest_on_a_budget(["Bartholomew Featherstonehaugh", "Ines"]) == 29
}
```

The limits are `max_heap_allocs`, `max_buffer_copies` and `max_steps`.

A `str` of up to 23 bytes is kept inside the value itself, so copying it asks for no memory.
Give a budget test some long text, or it can miss a clone.

## Reusing a buffer

`clear()` empties a `Vec` or a `std.bytes.Bytes` and keeps its room. A function that writes
into a buffer lent by its caller can run many times without asking for memory.

```blood
fn write_label(mut line: std.bytes.Bytes, shelf: u64) {
    line.clear()
    line.push_str("shelf number ")
    line.push_u64(shelf)
}

@budget(max_heap_allocs: 0)
priv fn label_on_a_budget(mut line: std.bytes.Bytes, shelf: u64) {
    write_label(mut line, shelf)
}

test "one buffer serves every label" {
    let line = std.bytes.Bytes.with_capacity(64)
    label_on_a_budget(mut line, 3)
    label_on_a_budget(mut line, 12)
    assert line.to_str()? == "shelf number 12"
}
```

## Wrapping arithmetic

Overflow traps in every build, because a total that silently wraps is a wrong answer that
looks right. `@overflow(wrap)` lets the `+`, `-` and `*` of one function wrap, which hashes
and checksums rely on. Division by zero still traps.

```blood
@overflow(wrap)
fn ticket_code(number: u32) -> u32 {
    number * 2654435761 + 17
}

test "the high part is dropped" {
    assert ticket_code(0) == 17
    assert ticket_code(2) == 1013904243
}
```

## Common mistakes

- Adding `.clone()` to quiet an ownership error in code that only reads. Borrow instead.
- Making a new `Vec` or `Bytes` in every round of a loop when one could be cleared and reused.
- Reading a budget as covering only the lines of its function. It covers what that calls too.
- Using `@overflow(wrap)` to silence a trap in a count or a price. There the trap is right, and
  the fix is a wider type or a check.
- Putting that annotation on a large function, which lets every other sum in it wrap too.

## Measuring first

Guessing where the time goes is unreliable. For a program with a `main`, `blood profile` shows
it: add `--lines` for the busiest lines, or `--alloc` for what takes memory.

Read next: `blood guide perf`
