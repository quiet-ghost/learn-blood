# Bytes

Files, sockets and devices deal in bytes, not in text or numbers. Something has to say what those
bytes mean, and check that they are what you expected. This topic builds bytes, searches them,
takes numbers out of them and turns them into text.

## Byte strings and Bytes

A `u8` is one byte, 0 to 255. `b"..."` writes several of them, and `\x1b` or `\n` stand for single
bytes. A `str` is text: bytes plus the promise that they are valid UTF-8. Not every run of bytes
keeps that promise, so the two are separate types and you convert on purpose.

A single byte is a number (`13`) or a character in single quotes (`'\r'`). `"\r"` in double quotes
is a `str`, even though it is only one byte long.

`std.bytes.Bytes` is a buffer that grows. `into_vec` hands its contents over without copying.

```blood
fn frame(word: str) -> Vec<u8> {
    let out = std.bytes.Bytes.new()
    out.push_byte(2)
    out.push_str(word)
    out.push_byte(3)
    out.into_vec()
}

test "a framed word" {
    assert frame("go") == b"\x02go\x03"
}

test "a byte written two ways" {
    let tab: u8 = '\t'
    assert tab == 9
}
```

## Views, slices and searching

A function that takes `[u8]` gets a view: it reads bytes that belong to someone else, whether they
are a byte string, a `Vec<u8>` or a `str`. A slice `data[a..b]` is a view too. Nothing is copied,
so cutting up a large input is cheap. In return, a view cannot outlive the bytes it looks at.

`find_byte(from, to, byte)` returns the position of the first match, or `to` when there is none.
It gives no `Option`, so compare the result with `to` before relying on it. Indexing at the end,
`data[data.len()]`, traps, and so does a slice that starts beyond it.

```blood
fn first_part(path: [u8]) -> [u8] {
    path[..path.find_byte(0, path.len(), '/')]
}

test "a slice of the input" {
    assert first_part(b"home/notes") == b"home"
    assert first_part(b"home") == b"home"
}
```

`std.bytes.starts_with(data, prefix)`, `std.bytes.eq(a, b)` and `std.bytes.trim_ascii(data)` work
on views as well.

## Reader and byte order

Input can be shorter than its format says. A `std.bytes.Reader` takes values from the front of a
view and remembers where it is. Each read gives an `Option`, so a short input is something you
handle rather than a trap. `take(n)` gives the next `n` bytes as a view, and `remaining()` says
how many are left.

Numbers of several bytes are stored big end first (`_be`) or little end first (`_le`). The format
you are reading decides which. Picking the wrong one raises no error: you just get another number.
A `Bytes` buffer writes them the same two ways.

```blood
test "the same two bytes, both ways" {
    let big = std.bytes.Reader.new(b"\x01\x02")
    let little = std.bytes.Reader.new(b"\x01\x02")
    assert big.u16_be() == .Some(258)
    assert little.u16_le() == .Some(513)
    assert big.u8() == .None
}

test "writing a number" {
    let out = std.bytes.Bytes.new()
    out.push_u16_be(258)
    assert out.into_vec() == b"\x01\x02"
}
```

## Text from bytes

Check bytes once, where they come into the program, and pass a `str` on from there.
`std.bytes.to_str` checks them and fails with `std.Malformed`, which says where the trouble is.
`std.text.from_utf8_lossy` never fails: it puts a replacement character where the input is broken,
which suits a log message and not data you mean to keep.

```blood
test "checked and lossy" {
    assert (std.bytes.to_str(b"ok") ?? "?") == "ok"
    assert (std.bytes.to_str(b"\xff") ?? "?") == "?"
    assert std.text.from_utf8_lossy(b"a\xffb") == "a\u{FFFD}b"
}
```

One character can take several bytes. If input arrives in pieces, join them before checking, or a
character cut in two looks broken.

Read next: `blood guide bytes`
