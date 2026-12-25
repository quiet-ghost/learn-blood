# Services

A service is how a Blood function reaches something beyond its arguments: the clock, files, the
screen, or anything you want to be able to swap. The same function can then run against the real
machine in a program and against a pretend one in a test.

Without that, code that reads the clock can only be tested by waiting, code that writes files
leaves them on your disk, and a signature does not show that either of them happens.

## Saying what you need

`needs` lists the services a function uses. Whoever calls it needs them too, and so on up, until
a `provide` or the program's `main` answers. Leave one out and the checker stops you with
`service_wiring` before anything runs.

```blood
fn uptime_minutes() -> u64 needs { std.sys.Clock } {
    std.sys.Clock.now() / 60_000_000_000
}
```

## Providing a layer

A layer is one way of answering a service, and `provide` picks it for a block. A program's
`main` only lists what it needs and is given the real thing. A test has to choose: a common
mistake is to call such a function with no `provide` around it.

```blood
test "a clock you move yourself" {
    provide { std.sys.Clock.Test } {
        assert uptime_minutes() == 0
        std.sys.Clock.Test.advance(std.time.seconds(180))
        assert uptime_minutes() == 3
    }
}
```

## Your own services

A `service` names operations and a `layer` writes them. A layer may take a value.

```blood
service Thermometer {
    fn celsius() -> u64;
}

layer Thermometer.At(degrees: u64): Thermometer {
    fn celsius() -> u64 {
        degrees
    }
}

fn advice() -> str needs { Thermometer } {
    if Thermometer.celsius() < 20 { "coat" } else { "no coat" }
}

test "advice on a cold day and a warm one" {
    provide { Thermometer.At(8) } {
        assert advice() == "coat"
    }
    provide { Thermometer.At(25) } {
        assert advice() == "no coat"
    }
}
```

Code names the service and never the layer, which is what makes the swap possible. A function
that picks its own layer inside decides for every caller, tests included.

## Wrapping a layer

A layer that `needs` its own service sits on top of another one. In a list, a call reaches the
layer named last first.

```blood
layer Thermometer.InSun: Thermometer needs { Thermometer } {
    fn celsius() -> u64 {
        Thermometer.celsius() + 5
    }
}

test "the sun adds five degrees" {
    provide { Thermometer.At(18), Thermometer.InSun } {
        assert Thermometer.celsius() == 23
        assert advice() == "no coat"
    }
}
```

The order is part of the meaning. Two wrappers listed the other way round can give another
answer, and no error tells you which order you meant, so assert it.

```blood
layer Thermometer.Rounded: Thermometer needs { Thermometer } {
    fn celsius() -> u64 {
        Thermometer.celsius() / 10 * 10
    }
}

test "the order of the wrappers changes the answer" {
    provide { Thermometer.At(18), Thermometer.InSun, Thermometer.Rounded } {
        assert Thermometer.celsius() == 20
    }
    provide { Thermometer.At(18), Thermometer.Rounded, Thermometer.InSun } {
        assert Thermometer.celsius() == 15
    }
}
```

## Ready-made test layers

`std.sys.MemFs` keeps files in memory, `std.sys.Stdio.Capture` keeps what is printed, and
`std.sys.Clock.Test` and `std.sys.Env.Test` are a clock and an environment you control.

```blood
fn welcome(name: str) needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("welcome, $name\n")?
}

test "nothing touches the screen or the disk" {
    provide { std.sys.MemFs, std.sys.Stdio.Capture } {
        std.sys.Fs.write("/motd", std.bytes.of_str("hello"))?
        assert std.sys.Fs.read_text("/motd")? == "hello"
        welcome("Ada")?
        assert std.sys.Stdio.Capture.stdout_text()? == "welcome, Ada\n"
    }
}
```

Each `provide` of these starts fresh, so nothing carries over from one block or test to the
next. Two more things catch people out with files: `write` replaces the whole file, and `??`
after a read covers every failure, not only a file that is not there.

```blood
test "what a second block and a second write see" {
    provide { std.sys.MemFs } {
        std.sys.Fs.write("/motd", std.bytes.of_str("hello"))?
        std.sys.Fs.write("/motd", std.bytes.of_str("bye"))?
        assert std.sys.Fs.read_text("/motd")? == "bye"
    }
    provide { std.sys.MemFs } {
        assert !std.sys.Fs.exists("/motd")?
    }
}
```

Read next: `blood guide effects`
