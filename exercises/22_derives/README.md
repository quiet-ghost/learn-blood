# Derives

`@derive` asks Blood to write code from a type's fields. Code like that is dull to write by hand,
and goes quietly wrong when a field is added and one function is not updated. Derived code
can't fall out of step.

A derive needs every field to support the same trait: `Ord` on a struct is refused if one of its
fields is a struct with no `Ord`.

A type gets only what you ask for. Using something it lacks, such as `==` on a struct with no
`Eq`, is refused, and the message names the missing trait.

## Comparing, hashing, printing

| Derive | Gives |
|---|---|
| `Eq` | `==` and `!=` |
| `Ord` | ordering and `sort` |
| `Hash` with `Eq` | use as a map key or set member |
| `Show` | use inside text |

A derived `Ord` compares fields in the order they are declared. For an enum, an earlier variant
is smaller. So moving a line in a declaration can change how a list sorts, with nothing refused.

```blood
@derive(Copy, Eq, Ord, Hash, Show)
struct Release {
    major: u64
    minor: u64
}

test "the first field matters most" {
    assert Release { major: 2, minor: 0 } > Release { major: 1, minor: 9 }
    let seen: Set<Release> = Set.new()
    let _ = seen.insert(Release { major: 1, minor: 0 })
    assert seen.contains(Release { major: 1, minor: 0 })
    let first = Release { major: 1, minor: 0 }
    assert "$first" == "Release { major: 1, minor: 0 }"
}
```

## JSON

Text from a file or the network can hold anything. `std.Json` reads and writes a struct, and
checks the text while reading, so the rest of the program only sees complete values of the right
types. A missing key is refused unless the field has a default or is an `Option`.

```blood
@derive(std.Json)
struct Track {
    title: str
    @std.Json(rename: "length-s") seconds: u64
    stars: u64 = 0
}

test "a track from text and back" {
    let track = std.json.decode<Track>(r#"{"title":"Rain","length-s":95,"by":"me"}"#)?
    assert track.seconds == 95
    assert track.stars == 0
    assert std.json.encode<Track>(track) == r#"{"title":"Rain","length-s":95,"stars":0}"#
}
```

Keys the struct doesn't know are skipped. That lets newer files be read by older programs, but
it also means a misspelt key goes unnoticed when its field may be left out. A struct can ask to
refuse them instead:

```blood
@derive(std.Json)
struct Reading {
    sensor: str
    note: Option<str>
}

@derive(std.Json)
@std.Json(deny_unknown_fields: true)
struct Strict {
    sensor: str
    note: Option<str>
}

test "a misspelt key is skipped unless the struct refuses it" {
    let text = r#"{"sensor":"roof","nota":"wet"}"#
    let loose = std.json.decode<Reading>(text)?
    assert loose.sensor == "roof"
    assert loose.note is .None
    let refused = try {
        let _ = std.json.decode<Strict>(text)?
        false
    } catch {
        std.json.Bad { .. } => true
    }
    assert refused
}
```

## Command lines

`cli.Command` turns a struct's fields into arguments. A field is an option named after it unless
an attribute says otherwise. A `bool` is a switch. Other plain fields must be given, unless they
have a `default`. A command line that doesn't fit fails with `cli.Usage`, whose `message` says
what was wrong.

```blood
@derive(cli.Command)
struct Greet {
    @cli.Command(positional: true)
    name: str
    @cli.Command(short: "r", default: "1")
    repeat: u64
    shout: bool
}

test "arguments fill the struct" {
    let greet = cli.parse<Greet>(["--shout", "Sam", "-r", "3"])?
    assert greet.name == "Sam"
    assert greet.repeat == 3
    assert greet.shout
}
```

In a program, the arguments come from the shell instead of a list, and `--help` is written for you.

Read next: `blood guide std`
