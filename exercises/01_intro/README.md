# Getting started

Blood is a compiled language with static types: the kind of every value is known before the
program runs, so many mistakes are found while you are still writing it. You learn Blood here
by repairing small programs, one new idea at a time.

## How the course works

Keep the exercise file open in your editor and the course runner beside it.

1. Read the comment at the top of the file. It teaches the idea and ends with your task.
2. Read what Blood says in the runner.
3. Edit the file and save it. The runner checks it again on every save.
4. Press `n` to move on once the exercise passes.

Press `h` if you want a hint. Change the code above the tests line and leave the tests as they
are: they describe what the code has to do.

## Functions

`fn` defines a function. Parameters and the result have written types, so Blood can check every
call against them. The last expression in the body is the result.

```blood
fn double(n: u64) -> u64 {
    n * 2
}
```

No semicolons are needed, and comments start with `//`. If you leave out `-> u64`, Blood takes
it that the function returns nothing, so a body that ends in a number is refused with
`type_mismatch`.

## Tests

Blood can check that the types in a function fit together. It cannot know what you meant the
function to do: `n + 2` is as acceptable to it as `n * 2`. A `test` block says what is right,
with `assert` lines that must all be true.

```blood
test "doubling a number" {
    assert double(2) == 4
    assert double(5) == 10
    assert double(0) == 0
}
```

Use several inputs, because one can pass by luck: `2 + 2` and `2 * 2` are both 4.

## Two kinds of failure

They happen at different times, and you fix them differently.

**Blood refuses the code.** It checks code before running it. The runner then shows, in place
of test results, an error code and what is wrong, the position as `file:line:column`, and that
line of the file:

```text
type_mismatch: expected `u64`, found `str`
  --> exercises/.../shop.blood:4:5
   |
 4 |     the line itself
```

Read the code and the message before you change anything: they say what Blood expected and
what it got. The position is where Blood noticed, which is often, but not always, where the
mistake is. Blood itself, run in a shell, prints the same facts on one line.

**A test fails.** The code was accepted and ran, and gave a wrong answer. When a false `assert`
compares two numbers or two pieces of text with `==`, both are shown, the left one first:

```text
  values: 30 != 36
```

Here the left side of the `==` came to 30 and the right side was 36. Work backwards from the
difference. Changing the expected number only hides the problem.

## Typed holes

A hole marks code that has not been written yet. It states the type it stands for:

```text
fn area(width: u64, height: u64) -> u64 {
    ?1: u64
}
```

A test that uses a function with a hole in it is refused with `typed_hole`, even if it would
never reach that line, so half-finished work cannot pass for finished. The message names the
type that is needed and the values you can use at that spot. That makes a hole a way to ask
Blood a question in the middle of writing a program.

## Built-in documentation

`blood guide` prints an overview of the language in your shell. `blood guide list`
shows every topic it covers.

Read next: `blood guide overview`
