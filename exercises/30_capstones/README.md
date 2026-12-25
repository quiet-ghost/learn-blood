# Capstones

Four small programs to finish the course. Nothing new is taught here. Each file describes a
program, gives you most of its shape and leaves the important parts for you, marked TODO.

The stubs compile, so you can work on one part at a time and watch its tests pass. Each test is
named after the part it checks, and the last one tries the program as a whole.

## The projects

**capstone1, a log summary.** Read the lines of a web server's log, refuse the broken ones with
their line number, and count what happened. It draws on strings, maps and typed failures.

**capstone2, a saved to-do list.** Keep a list in a JSON file through the file service, and
test it without touching your disk.

**capstone3, a calculator.** Turn text such as a sum with brackets into a tree, then work the
tree out. It draws on enums that hold themselves, functions that call one another and failures.

**capstone4, a message format.** Pack messages into bytes and read them back, refusing damaged
ones. A contract and a property test keep the two halves honest.

## Habits that pay off

Decide what each kind of bad input should do before writing the code. A default is for a case
you have named. Using it for every failure hides the ones you did not expect.

```blood
/// The seats asked for. Only an empty answer means one.
fn seats(answer: str) -> u64 fails { std.Malformed, std.Overflow } {
    if answer.is_empty() { 1 } else { std.num.parse_u64(answer)? }
}

test "a default is for the case it was meant for" {
    assert seats("")? == 1
    assert seats("4")? == 4
    // `??` covers every failure, so a typing mistake books a seat.
    assert (seats("four") ?? 1) == 1
}
```

The other mistakes worth watching for:

- Writing all the TODOs before running the tests. One at a time keeps the errors few.
- Keeping a view of something and then changing it. Copy what you need to hold on to.
- Testing only the input that works. The broken and the empty ones are where programs fail.

## When you are done

The language has more than this course covers, and its own documentation is built in:
`blood guide list` shows every topic.

Read next: `blood guide std`
