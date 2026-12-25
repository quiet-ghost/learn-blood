# Moving to a newer Blood

Blood is early: a new release can change syntax, the standard library, diagnostic codes and the
output of its commands, with no backward compatibility. Do one upgrade on its own branch, starting
from a tree with no uncommitted changes, because some steps overwrite files under `exercises/`.

In the steps below, `X.Y.Z` is the new version. `course/` is hidden from `rg` and `fd` by `.ignore`;
use `rg --no-ignore-dot` or `fd --no-ignore` to search it.

## 1. Read the release notes

Read the notes of every release after the current pin, up to the new one, and above all their
breaking changes: <https://github.com/anomalyco/blood/releases>. Note new features that deserve a
lesson.

## 2. Install it and move the pin

```sh
blood toolchain install X.Y.Z
```

Then change the one `toolchain:` line in `runner/package.blood`. The runner, the generated manifests
and CI all read the version from there. The version strings in the runner's tests are test data.

## 3. Fix the runner

```sh
(cd runner && blood check && blood lint && blood test)
```

Do this first: every `./learn-blood` command builds the runner, so nothing below works until it
compiles. The runner also reads what `blood check` and `blood test` print with `--json`, so look for
changes to that in the release notes.

## 4. Refresh the generated manifests

```sh
./learn-blood sync
```

This adds missing files under `exercises/` and updates the pin in the generated manifests. It doesn't
overwrite an exercise file.

## 5. Refresh the lock files

A lock file for one of Blood's own packages names the release tag, so each one must be written again.

```sh
find course -name '*package.lock'
```

For each exercise in that list, lock a scratch copy (after `sync`, so that its manifest has the new
pin) and copy the file back:

```sh
tmp=$(mktemp -d)
cp -R exercises/TOPIC/NAME/. "$tmp"
(cd "$tmp" && blood pkg lock)
cp "$tmp/package.lock" course/TOPIC/NAME/package.lock
rm -rf "$tmp"
```

For a `course/TOPIC/readme.package.lock`, do the same with a scratch folder that holds
`readme.package.blood`, renamed to `package.blood`, with `{{toolchain}}` replaced by the new version.

Run `./learn-blood sync` again to copy the new lock files into `exercises/`.

## 6. Check the course

```sh
./learn-blood verify
```

While fixing, check one exercise or one topic folder at a time:
`./learn-blood verify NAME` or `./learn-blood verify 06_loops`.

| It says | Likely cause and fix |
|---|---|
| `should fail with the compile error CODE, but got: ...` | The code was renamed, or another error now comes first. If the new message still teaches the lesson, update `fails` in `topic.json`; otherwise change the starter. |
| `should fail with ..., but it passes` | Blood now accepts or handles the starter. Find another way to show the idea, or replace the exercise. |
| `should fail with a failing test` or `the trap CODE`, but got a compile error | Syntax or the standard library changed. Fix the starter and the solution together. |
| `does not pass` | The solution, or a lesson's examples, no longer work. Look up the current form with `blood guide TOPIC`. |
| `\`blood check\` is not clean` | A new warning. Fix it in the solution, and in the starter if it is there too. |
| `the mutant "..." doesn't compile` | Update `replace` in `topic.json` to the new syntax. |
| `its tests don't notice the mutant` | Behaviour changed. Fix the tests or the mutant. |
| `course/explanations/CODE.md is missing` | The starter now fails with a code that has no explanation. See step 9. |
| `fails in a way that has no explanation` | The runner can't name the failure. Look at what Blood prints and at how `runner/outcome*.blood` reads it. |
| `the solution breaks a rule` or `the starter breaks a rule` | Syntax changed. Update `rules` in `topic.json`, or the code. |

Keep the rules in [COURSE_FORMAT.md](COURSE_FORMAT.md): a starter fails for the lesson's reason only,
and the tests are the same in starter and solution.

## 7. Copy changed starters to `exercises/`

`sync` leaves existing exercise files alone. For each starter you changed:

```sh
./learn-blood reset NAME
```

This rewrites only the files the course provides, losing any edits to them. It deletes nothing: a
file that the upgrade removed or renamed stays in the exercise's folder, where Blood may still load
it. `./learn-blood verify --clean` reports such a file as `is not part of the exercise`; delete it by
hand. It also lists the files that still differ from their starters. It doesn't report a leftover
`package.lock`, so if an exercise no longer has one, delete the old copy yourself.

## 8. Check quoted messages

`verify` compares diagnostic codes, not the wording in comments, hints and lessons. Search for the
old codes and messages, and compare what you find with what Blood prints now
(`./learn-blood run NAME` on an untouched starter):

```sh
rg --no-ignore-dot -i 'error|trap|warning|refuses' course exercises
```

Also check that each `guide` value in the `topic.json` files is still a `blood guide` topic. If the
topics changed, update the list of them in `runner/explain.blood`, which `verify` checks the
`guide:` lines of the explanations against.

## 9. Check the explanations

A release may rename diagnostic codes and trap codes, or add new ones. Each file in
`course/explanations/` is named after one.

- A renamed code: rename its file, and update `fails` in `topic.json` if a starter uses it.
- A new code: write its file, following [COURSE_FORMAT.md](COURSE_FORMAT.md).

`verify` reports a starter's code that has no explanation. It doesn't report a file for a code that
no longer exists, or a missing file for a code that only a learner's mistake would cause. It also
can't tell whether an existing text is still true. To check one:

1. Read the release notes for changes to the code and to the feature it is about.
2. Write a small program that should cause the code, and run it on the new version:

   ```sh
   tmp=$(mktemp -d)
   printf 'Package { name: "app", caps: [], toolchain: "X.Y.Z" }\n' > "$tmp/package.blood"
   # write the program to "$tmp/app.blood", starting with: namespace app
   (cd "$tmp" && blood check)   # a runtime trap needs a test block and `blood test`
   ```

3. Compare every statement in the file with what Blood does, including the longer text: its wrong
   example should still cause the code, and its right one should pass.

Remove the scratch folder afterwards.

## 10. Add lessons for new features

- Put the exercise where the things it needs have already been taught. An exercise may use only what
  comes before it.
- Add its folder under `course/TOPIC/`, list it in `topic.json` in the order learners should meet it,
  and add a row to [CURRICULUM.md](CURRICULUM.md).
- A new topic is a `course/NN_name/` folder with a `topic.json`, and a lesson in
  `exercises/NN_name/README.md`. Topics run in the order of their folder names.
- Exercise names are unique. Progress is saved by name, so renaming an exercise forgets that a
  learner solved it. If you renumber topic folders, move them in both `course/` and `exercises/`.
- Every exercise needs a `hint.md` and a `learned.md`. If its starter fails with a code that has no
  explanation yet, write one. If the task depends on something no test can see, add `rules` to its
  entry in `topic.json`.
- Run `./learn-blood sync`, then `./learn-blood verify NAME`.

For existing exercises whose behaviour changed, reread `learned.md`, and check that each rule still
matches the current syntax. A `not` rule whose text can no longer appear passes everything, and
`verify` doesn't notice.

## 11. Update the documents

In `README.md`, change the version (install commands and links), the exercise and topic counts, and the
screenshots in `docs/images/` if the screens changed. Change the version in `EDITORS.md` and
`REFERENCE.md` too, and compare the Neovim setup in `EDITORS.md` with Blood's Neovim page for the new
release. Update `COURSE_FORMAT.md` if the format changed.

```sh
rg -n -F 'OLD_VERSION' README.md docs
```

## 12. Final check

```sh
(cd runner && blood check && blood lint && blood test)
./learn-blood verify --clean
```

## Checklist

- [ ] Release notes read, breaking changes noted
- [ ] New toolchain installed and the pin in `runner/package.blood` changed
- [ ] Runner passes `blood check`, `blood lint` and `blood test`
- [ ] `./learn-blood sync` run
- [ ] Lock files written again and synced
- [ ] `./learn-blood verify` reports no problems
- [ ] Changed starters copied to `exercises/` with `reset`, leftover files deleted
- [ ] Quoted error text and `guide` topics checked
- [ ] Explanations checked against the new version, renamed and new codes covered
- [ ] New lessons added, `CURRICULUM.md` updated
- [ ] `learned.md` and rules written for new exercises and checked for changed ones
- [ ] README updated
- [ ] `./learn-blood verify --clean` reports no problems
