# Calling C

Blood can use libraries written in C, so code that already exists does not have to be written
again. The price is that Blood cannot check what C does. You describe each C function once, and
then call it like any other service.

## Declaring functions

An `extern service` names the C functions. Each line gives Blood types and, after `=`, the C
name. Calling one needs the service, and a test provides it.

```blood
extern service Chars {
    fn lower(c: i32) -> i32 = "tolower"
}

fn lowered(letter: u8) -> u8 needs { Chars } {
    Chars.lower(letter.to_i32()).to_u8()
}

test "C lowers a capital letter" {
    provide { Chars } {
        assert lowered(81) == 113
        assert lowered(55) == 55
    }
}
```

The package has to allow it. `package.blood` lists the C names that may be called, so anyone
can see in one place which C code the package reaches:

```text
Package { name: "shop", caps: [], ffi: Ffi { symbols: ["tolower"] } }
```

## Getting the types right

Blood cannot see the C code, so it trusts your declaration. A wrong type gives wrong answers or
a crash, not an error message. C's `int` is `i32`, `double` is `f64`, and for `long` and
`size_t` there are `std.ffi.CLong` and `std.ffi.CSize`.

## Text

C expects text to end in a zero byte, which a `str` does not have. `std.ffi.CStr.from_str`
makes such a copy. The copy lives in an arena, `std.mem.Arena`: a pool of memory that is freed as a
whole when its `provide` block ends.

```blood
extern service CText {
    fn length(text: std.ffi.CStr) -> std.ffi.CSize = "strlen"
}

test "C reads a Blood string" {
    provide { std.mem.Arena, CText } {
        let name = std.ffi.CStr.from_str("Mina")?
        assert CText.length(name).to_u64() == 4
    }
}
```

## Buffers

A `[u8]` becomes two C arguments, a pointer and then a length. That suits the many C functions
that take both, and it needs no copy.

```blood
extern service CBounded {
    fn length(text: [u8]) -> std.ffi.CSize = "strnlen"
}

test "C gets the bytes and how many there are" {
    provide { CBounded } {
        assert CBounded.length(b"Mina").to_u64() == 4
        assert CBounded.length([72, 105, 0, 33]).to_u64() == 2
    }
}
```

## Structs

A struct that goes to C is marked `@repr(C)`, which lays it out as C does. A plain parameter
passes a pointer that C only reads. `mut` lets C write into it.

```blood
@repr(C)
struct Moment {
    seconds: i64 = 0
    nanos: i64 = 0
}

extern service WallClock {
    fn read(clock: i32, mut out: Moment) -> i32 = "clock_gettime"
}

test "C fills in the struct" {
    provide { WallClock } {
        let now = Moment {}
        assert WallClock.read(0, mut now) == 0
        assert now.seconds > 1700000000
    }
}
```

## Common mistakes

- Declaring a C function without adding its name to `ffi.symbols` in `package.blood`.
- Guessing a type. Copy it from the C manual page or header: `long` is not `int`.
- Passing `[u8]` to a function that expects only a pointer. It gets the length as well, and
  every later argument is shifted by one.
- Leaving out `mut` where C writes. You have then told Blood the value will not change.
- Letting C keep a pointer for later. Blood may free the buffer after its last use.
- Ignoring the result. C has no failures: an error comes back as a value such as -1, and
  nothing makes you look at it.

Read next: `blood guide ffi`
