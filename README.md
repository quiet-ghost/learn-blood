<div align="center">

# learn-blood

**Learn the [Blood](https://github.com/anomalyco/blood) programming language by fixing small broken programs.**

[![CI](https://github.com/quiet-ghost/learn-blood/actions/workflows/ci.yml/badge.svg)](https://github.com/quiet-ghost/learn-blood/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Get started](#get-started) · [What you'll learn](#what-youll-learn) · [Editor setup](docs/EDITORS.md) · [All keys and commands](docs/REFERENCE.md)

<img src="docs/images/not-solved.png" alt="learn-blood showing an unsolved exercise: Blood's error with the line and column marked, and a card that explains what the error means, why it happens and what to look for" width="680">

</div>

learn-blood is a hands-on course in the style of [Rustlings](https://github.com/rust-lang/rustlings).
Edit an exercise in your own editor and save it. The course checks it right away and explains what
went wrong.

- **114 exercises in 30 topics**, from your first function to concurrency and calling C.
- **Errors explained in plain English:** what happened, why Blood has the rule, and what to look for.
- **Help when you need it:** a lesson for every topic, and a hint and solution for every exercise.
- **Works with any editor**, and saves your progress as you go.
- **Written in Blood**, including the program that runs the course.

It's made for people who can already program a little in any language. You don't need to know Blood
or Rust.

## Get started

You need Linux (x86-64), Git and Clang 16 or newer. macOS may work but hasn't been tested, and Windows
isn't supported.

### 1. Install Blood 0.0.23

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/v0.0.23/tools/install/install.sh
sh install.sh --version 0.0.23
export PATH="$HOME/.blood/bin:$PATH"
```

Add the last line to your shell's startup file, such as `~/.bashrc` or `~/.zshrc`, so that new
terminals can find Blood.

Already have a different version? Run `blood toolchain install 0.0.23` instead. Your default version
stays the same.

### 2. Start the course

```sh
git clone https://github.com/quiet-ghost/learn-blood.git
cd learn-blood
./learn-blood
```

The first start takes a few seconds, because it builds the course program.

### 3. Solve your first exercise

1. Leave the course running, and open the file it shows in your editor, in another window or pane. The
   first one is `exercises/01_intro/intro1/intro1.blood`.
2. Read the comment at the top of the file. It teaches one idea and gives you a task.
3. Fix the code and save. The course checks it again on every save.
4. When it's solved, press `n` for the next exercise.

<div align="center">
<img src="docs/images/solved.png" alt="learn-blood showing a solved exercise, with a short note on what you just learned and the next exercise" width="680">
</div>

## Useful keys

| Key | What it does |
|---|---|
| `n` | Go to the next exercise, once this one is solved |
| `h` | Show a hint |
| `w` | Explain the error in more detail |
| `t` | Read the topic's lesson |
| `l` | List all exercises and jump to one |
| `x` | Reset the exercise to how it started |
| `q` | Quit; your progress is saved |

See [all keys and commands](docs/REFERENCE.md).

## What you'll learn

| Part | Topics |
|---|---|
| **The basics** | Variables, functions, numbers, `if`, loops, strings |
| **Your own types** | Structs, enums, options |
| **Ownership** | Borrowing, `mut`, `move`, cloning, views, linear values |
| **Collections** | Vectors, closures, maps and sets |
| **Failures** | `fails`, `?`, `??`, `try` and `catch`, `defer` |
| **Larger programs** | Modules, generics, traits, derives |
| **Services** | `needs`, `provide`, layers, replacing files and clocks in tests |
| **Testing** | Seeded and property tests, contracts, refined types, model checking |
| **Concurrency** | Tasks, `race`, timeouts, channels, atomics |
| **Low-level work** | Bytes, performance, calling C |
| **Projects** | A log summary, a to-do list, a calculator, a message format |

Four quizzes along the way mix what you've learned so far. The [curriculum](docs/CURRICULUM.md) lists
every exercise.

## Common questions

**Can I skip an exercise?**
Yes. Press `l`, choose any exercise and press Enter.

**Where are the solutions?**
In `course/`, at the same path as the exercise. The course shows you the exact path when you solve one.

**Why does it need one exact version of Blood?**
Blood is at an early stage and changes often, so code that works in one version may not work in the
next. The course is updated and checked for one version at a time.

**It says `blood` isn't on my `PATH`.**
Run the `export PATH` line from step 1, then start the course again.

**My editor doesn't show errors or colors.**
You can still do the course, since it checks your files by itself. To add editor support, see
[editor setup](docs/EDITORS.md).

More help: [troubleshooting](docs/REFERENCE.md#troubleshooting).

## Found a problem?

If an exercise is confusing or something doesn't work, please
[open an issue](https://github.com/quiet-ghost/learn-blood/issues). Include the exercise's name and
what you saw.

Want to work on the course itself? Start with the [exercise format](docs/COURSE_FORMAT.md) and
[how to move to a newer Blood](docs/UPGRADING.md).

## License

[MIT](LICENSE). learn-blood is an independent project, not affiliated with Blood or Rustlings.
