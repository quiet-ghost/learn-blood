# Strings

Text has the type `str` and is stored as UTF-8. This topic covers putting values into text,
building it up, tidying it and cutting it apart. Most bugs with text come from two places: the
edge of a value inside a sentence, and the difference between a byte and a character.

## Values inside text

`$name` inserts a value. `${...}` inserts any expression, and marks where a name ends. `$$` is
a plain dollar sign. Without braces only the name is read, and what follows is ordinary text.
That compiles without complaint, so it shows only in the output:

```blood
fn seat_sign(row: u64, seat: u64) -> str {
    "row $row, seat ${seat + 1}"
}

test "names and expressions inside text" {
    assert seat_sign(3, 0) == "row 3, seat 1"
    let metres: u64 = 5
    assert "${metres}m" == "5m"
    assert "$$$metres" == "$5"
    assert "$metres + 1" == "5 + 1"
    assert "${metres + 1}" == "6"
}
```

## Building text

There is no `+` for text: `name + "!"` is refused with `invalid_operator`. To join a few
values, write one string with `$` in it. To build text over several steps, `push` adds to the
end of a `str`, growing it instead of making a new copy of the whole text each time.

```blood
fn countdown(from: u64) -> str {
    let text = ""
    let left = from
    while left > 0 {
        text.push("$left... ")
        left -= 1
    }
    text.push("go")
    text
}

test "text grows at the end" {
    assert countdown(3) == "3... 2... 1... go"
    assert countdown(0) == "go"
}
```

## Tidying and searching

These leave the original as it is and give you something new, so a call whose result you don't
keep does nothing. A `for` walks the pieces that `split` makes. A separator at the very end
makes one more, empty piece, which matters when you count them.

```blood
test "tidying text" {
    assert "  tea \n".trim() == "tea"
    assert "2024-06-01".replace("-", "/") == "2024/06/01"
    assert "cinnamon".contains("amon")
    let tags = ""
    for colour in "red,green,blue".split(",") {
        tags.push("<$colour>")
    }
    assert tags == "<red><green><blue>"
}

test "the original stays" {
    let title = "  tea "
    let tidy = title.trim()
    assert tidy == "tea"
    assert title == "  tea "
}
```

## Bytes and characters

Text is stored as UTF-8, where a plain English letter takes one byte and others take two, three
or four. `len()` counts bytes. `chars()` walks characters, each one given as its Unicode
number. A quoted character such as `'.'` is that number too, so the two can be compared. An
accent can also be written as a mark of its own after the letter, and `chars()` then gives
both.

Code that uses `len()` as a character count works until the first accent or symbol arrives.
Test text code with something like `é` or `€`, not only with plain letters.

```blood
test "bytes and characters" {
    assert "naïve".len() == 6
    let dots: u64 = 0
    for c in "a.b.c".chars() {
        if c == '.' {
            dots += 1
        }
    }
    assert dots == 2
}
```

## Cutting

`text[a..b]` is the part from byte `a` up to byte `b`. Both ends must fall between characters,
or the program stops with `utf8_boundary`: half a character is not valid text, so Blood won't
hand it to you. Positions from `len()` or from a fixed limit are the usual cause.
`is_char_boundary(n)` asks whether a cut is safe, and `floor_char_boundary(n)` steps back to
the nearest safe place. An end past the last byte also stops the program, with `bounds_check`.

```blood
test "cutting by byte position" {
    let word = "notebook"
    assert word[0..4] == "note"
    assert word[4..] == "book"

    let accented = "né"
    assert !accented.is_char_boundary(2)
    assert accented.floor_char_boundary(2) == 1
}
```

Read next: `blood guide language`
