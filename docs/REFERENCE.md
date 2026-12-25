# Keys, commands and troubleshooting

## Keys

| Key | On screen | What it does |
|---|---|---|
| `n` | next | go to the next unsolved exercise, once this one passes |
| `h` | hint | show the hint |
| `w` | why | open the longer explanation of the error |
| `t` | lesson | open the topic's lesson in the terminal |
| `r` | rerun | check again |
| `e` | edit | open the exercise in your editor (optional, see [editor setup](EDITORS.md#the-e-key)) |
| `l` | list | open the list of exercises |
| `c` | check all | check every exercise and update your progress; `q` stops it |
| `x` | reset | put the starter files back (asks first: `y` resets and your changes are lost, any other key keeps them) |
| `q` | quit | quit (Ctrl-C works too) |

In an explanation or a lesson (`↑↓ scroll`, `space page`, `g/G ends`, `q back`), you can also scroll
with `j` / `k` and PgUp / PgDn. Esc or the key that opened it goes back too. The bar there shows how
far you have got.

In the list:

| Key | On screen | What it does |
|---|---|---|
| arrows, `j` / `k` | move | move |
| Enter | go | go to the selected exercise |
| `x` or `r` | reset | reset the selected exercise (asks first) |
| `f` | filter | show all, pending or done |
| `g` / `G` | ends | go to the first or last exercise |
| PgUp / PgDn | | move by a page |
| `q` or Esc | back | back |

## Reading the screen

The top line has one mark for each exercise of the topic (`●` solved, `◆` the one you are on, `○` not
solved), and the count at the right and the bar under it show how much of the whole course is solved.
The badge says where the exercise stands: `NOT SOLVED` or `SOLVED`, `CHECKING` while a check runs,
`CHANGED` when a save waits for `r` (with `--manual-run`), and `CHECK STOPPED` or `FILE MISSING`
when it couldn't be checked.

The `What this means` card explains the error that Blood really reported, which may not be the one the
exercise started with.

## Commands

```text
./learn-blood                 watch the current exercise and check it on every save
./learn-blood run [NAME]      check one exercise and print the result
./learn-blood hint [NAME]     print the hint
./learn-blood lesson [NAME]   print the lesson of the exercise's topic
./learn-blood list            pick an exercise from the list (prints a table in a pipe)
./learn-blood reset NAME      put the starter files back, without asking
./learn-blood check-all       check every exercise and update your progress
./learn-blood --help          all commands and options
```

`./learn-blood --manual-run` starts watch mode without checking on save: press `r` to check.

## How the course works

- `exercises/TOPIC/README.md` is the lesson. Read it before the topic's first exercise, in your
  editor or with `t`.
- `exercises/TOPIC/NAME/NAME.blood` is the file you edit. A few exercises have several files; the
  runner shows which one to open first.
- The comment at the top of the file says what to do.
- Leave everything below the `// --- Tests: ...` line as it is. An exercise with changed tests isn't
  marked as done. Some exercises ask you to write the tests; those have no such line.
- A few tasks also ask for something a test can't see, such as leaving a field private. If your code
  breaks such a rule, the runner says so and the exercise isn't done yet.
- After an exercise passes, compare your answer with `course/TOPIC/NAME/solution.blood` (or the
  `solution/` folder).
- Your progress is in `.learn-blood/progress.json`. Deleting `.learn-blood/` forgets it. Your edited
  files stay as they are; `reset` puts one exercise back to its start.

## Colors and characters

Setting `NO_COLOR` turns the colors off and keeps the marks and lines. If your locale isn't UTF-8,
or `TERM` is `linux` or `dumb`, the runner draws them with ASCII characters instead (`dumb` also has
no color). Output that isn't a terminal is plain text.

## Troubleshooting

**`blood` is not found.** Install it as shown in the [README](../README.md#get-started), and make sure `$HOME/.blood/bin` is on your `PATH`.

**The pinned version is missing.** Run `blood toolchain install 0.0.23`. It doesn't change your
default version.

**An exercise uses the `verify` package.** `testing4`, `testing7` and `capstone4` do. The runner
downloads it by itself the first time one of them is checked, which needs a network connection once.

**Limits on a check.** So that a mistake such as an endless loop can't take over your computer, each
test gets ten seconds and all of a check two minutes. Each process of a check may also use 180 seconds
of processor time and 2 GB of memory (the memory limit works on Linux only). Stopping a check (a save,
`q`, Ctrl-C, closing the window) ends everything it started. If the runner itself is killed with
`kill -9`, Blood finishes its check by itself and ends each test at its ten seconds. To stop
the runner from another terminal, send the signal to `.learn-blood/bin/learn`, not to the
`learn-blood` script, which only waits for it: `pkill -f .learn-blood/bin/learn`.

**Disk use.** `.learn-blood/` grows to a few hundred MB. Everything in it is safe to delete, but it
also holds your progress. To keep that, delete everything except `progress.json` while the runner
isn't running:

```sh
find .learn-blood -mindepth 1 -maxdepth 1 ! -name progress.json -exec rm -rf {} +
```

The next run builds the runner again.

**No diagnostics in the editor.** Follow the [editor setup](EDITORS.md). In Neovim, check that `:set filetype?` says `blood`, and look at
`:checkhealth vim.lsp`. Start the editor from the `learn-blood` folder, with `blood` on its `PATH` and
version 0.0.23 installed. The runner doesn't depend on the editor, so it keeps checking your saves.

**A file is missing.** Press `x` in watch mode, or run `./learn-blood reset NAME`.

**Stopped unexpectedly.** Your exercise files are untouched. Run `./learn-blood run` to check the current
exercise without the full screen.
