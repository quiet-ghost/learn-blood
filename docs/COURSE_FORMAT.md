# Course format

How the exercises are stored, what each part must contain, and what `./learn-blood verify` checks.
The order of topics and the concept each exercise introduces are in [CURRICULUM.md](CURRICULUM.md).

## Where things live

```text
course/                          the source of truth (maintainers edit this)
  06_loops/
    topic.json                   title, guide topic and the exercises in order
    loops1/
      starter.blood              the pristine starter
      solution.blood             the reference solution
      hint.md                    shown when the learner presses h
      learned.md                 shown when the exercise passes
  explanations/
    use_after_move.md            what one error code means
exercises/                       the learner's working files (learners edit this)
  06_loops/
    README.md                    the lesson for the topic
    loops1/
      loops1.blood               a copy of course/06_loops/loops1/starter.blood
      package.blood              generated, so `blood test` and `blood lsp` work in this folder
```

Each exercise is its own Blood package because one file that doesn't load stops the whole package
from loading, and most starters are broken on purpose. `reset` copies the starter from `course/`;
it never uses Git. `./learn-blood sync` adds missing files under `exercises/` and refreshes the
generated manifests, and never overwrites an exercise file that is already there.

## topic.json

```json
{
  "title": "Loops",
  "guide": "language",
  "exercises": [
    { "name": "loops1", "concept": "for over a range", "fails": "test" },
    { "name": "loops3", "concept": "loop with state", "fails": "compile:loop_arity_mismatch" }
  ]
}
```

- `guide`: the `blood guide` topic to read next.
- `name`: lower-case letters and digits, unique in the course. It is also the namespace, the package
  name and the file name.
- `concept`: the one new idea, in a few words. `list` shows it.
- `fails`: how the untouched starter must fail.
  - `compile:CODE`: Blood refuses it, and this is the code of the first diagnostic in file order.
  - `test`: it compiles, and an `assert` fails or a test ends with an uncaught failure.
  - `trap:CODE`: it compiles, and a test ends with this runtime trap.
- `tests` (optional): `"learner"` when writing the tests is the task. Then `mutants` is required.
- `mutants` (optional): broken versions of the code that the learner's tests must catch. Each one is
  `{ "find": "a + b", "replace": "a - b", "say": "add subtracts instead" }`. `find` must appear exactly
  once in both the starter and the solution, above the learner's tests.
- `open` (optional): for an exercise with several files, the one to open first.

## A starter

```blood
// loops1: Counting with `for`
//
// `for i in 0..5` runs its block with i = 0, 1, 2, 3 and 4: the end is left out.
// `0..=5` includes the end.
//
// Your task: `sum_to(n)` should add every number from 1 up to and including n.

namespace loops1

fn sum_to(n: u64) -> u64 {
    let total: u64 = 0
    for i in 1..n {
        total += i
    }
    total
}

// --- Tests: read them, but leave them as they are. ---

test "sum_to includes the last number" {
    assert sum_to(3) == 6
    assert sum_to(10) == 55
}
```

- **Header comment.** Line 1 is `// NAME: Short title`. Then the idea in plain, direct English for
  someone who can program but has never seen Blood, then a paragraph that starts with `Your task:`.
  Teach one new idea, and say in a sentence why it matters: what it protects against or makes
  possible. Use at most 24 lines of at most 95 columns. Never say which line is wrong when finding
  it is the point.
- **Code.** Small, realistic and in current Blood style (`blood guide style`). Don't use anything that a
  previous exercise or this header hasn't taught; if you can't avoid it, explain it in a short comment.
- **Failure.** It fails for the reason the lesson is about, and only that one.
- **Marker.** Everything below the `// --- Tests: ...` line must be the same in starter and solution.
  The runner won't mark an exercise as done if that part changed. Exercises with
  `"tests": "learner"` have no marker.
- **Tests.** Use several inputs, including an edge case, so that hard-coding a value or skipping the
  lesson doesn't pass. A test's name can't be the same as a function's name.

**Typed holes.** `?1: u64` marks a value the learner must write. Put it first in its block or in
parentheses, `half + (?1: u64)`: on a line of its own after another statement, Blood reads the `?` as
part of that statement.

Vary the task: fix a compile error, fix a bug, fill in a body, write a function, write a test.

## A solution

The same file with the smallest natural fix, the same header, the same tests, and no leftover
"fix me" comments. A short comment may explain why it works. It must pass `blood check` and
`blood test` without warnings.

## A hint

`hint.md` is plain text for a terminal: two to eight short lines, no headings. Point at what to look
at and what to look up. Show syntax on a different example if it helps. Don't paste the answer, and
don't repeat the header.

## An after-pass note

`learned.md`, next to `hint.md`, is shown when the exercise passes: two to five short lines of plain
text for a terminal, no headings. Say what was wrong in the starter and why the rule or the fix works.
The learner may have solved it another way, so write about the problem and the rule, not about "your
change". Don't describe the solution line by line.

## Explanations of errors

`course/explanations/CODE.md` explains one diagnostic code or runtime trap. The runner shows it below
Blood's own output, chosen by what the latest check really produced, not by what the starter was meant
to cause. Failures without a code of their own use these names: `assert_failed`, `uncaught_failure`,
`property_failed`, `deadlock` and `timeout`.

```text
guide: ownership

What: a value was used after it had been given away.
Why: the new owner may already have changed or freed it, so reading it here could give nonsense.
Look for: the line that moved it, and whether that place needed to keep it.

---
A longer text, shown with the w key: a small example that has nothing to do with any exercise, the
usual causes, and the usual ways out with what each one costs.
```

- `guide` names the `blood guide` topic to read next.
- The short part has exactly these three entries, in at most seven lines of at most 95 columns.
- It is true for every program with this code. It never mentions an exercise, a name from one, or the
  change that solves one. Examples declare no name that a starter or solution declares.
- Every statement is checked against Blood's guide, compiler or a small program that was run.

A code without a file gets Blood's output and a pointer to a guide topic, never a guess.

## Rules a test can't check

Some tasks depend on something no test can see, such as leaving a field `priv`. Use this sparingly:

```json
"rules": [
  { "must": "priv level: u64", "say": "Leave `level` private: the point is to work with it from outside." },
  { "not": ".clone()", "say": "This works without a copy." }
]
```

After the tests pass, the runner looks for the text in the learner's file, ignoring comments and
differences in spacing. If a rule is broken the exercise isn't done, and `say` is shown.

## A topic README

`exercises/TOPIC/README.md`: a `# Title`, a one- or two-sentence introduction, then a few short
sections with one small example each, and a last line that points to `blood guide TOPIC`. At most
about 120 lines.

All ` ```blood ` blocks in one README are joined in order, put under `namespace readme` (unless the
first block starts with its own `namespace` line) and run with `blood test`, so they must compile
together, use different names, and prove what they claim with `test` blocks. Use ` ```text ` for
output and for code that is wrong on purpose.

## Special manifests

The generated manifest is `Package { name: "loops1", caps: [], toolchain: "..." }`. An exercise that
needs more has a `package.blood` template next to its starter, and a topic whose README needs more has
`course/TOPIC/readme.package.blood`. Write `toolchain: "{{toolchain}}"` in a template, never a version
number. An exercise with dependencies also has the `package.lock` that `blood pkg lock` writes, and a README
with dependencies has `course/TOPIC/readme.package.lock`.

An exercise with several files has `starter/` and `solution/` folders instead of `starter.blood` and
`solution.blood`. They hold every file the learner sees, `package.blood` included. In a workspace the `toolchain` line belongs
in `workspace.blood`, also as `{{toolchain}}`.

## Limits of a check

A check has ten seconds per test and two minutes in all, and each of its processes has 180 seconds of
processor time and 2 GB of memory (see [troubleshooting](REFERENCE.md#troubleshooting)). Exercises,
starters and solutions alike, must stay far below these limits.

## What verify checks

For every exercise:

- all parts exist: starter, solution, hint and after-pass note
- the starter fails as `fails` says, and that failure has an explanation
- the solution passes `blood check` and `blood test`, and the tests are the same in both
- every mutant makes the solution's tests fail, and starter and solution follow the `rules`

For every topic README, the examples compile and pass. For every explanation, the three entries, the
limits and the `guide` topic are right, it names no Blood version, and it shares no declared name with
an exercise.

It reads only `course/` and the topic READMEs, never the learner's edited files, and it works in a
scratch folder. `--clean` also requires every file under `exercises/` to equal its pristine starter.

CI also runs `python3 tests/no_leftovers.py` (it needs Python 3, no packages). It starts checks that
never end, stops them in every way and fails if a process survives.
