# Curriculum

The order of the course and the one new idea in each exercise. An exercise may use only what the
exercises above it have taught.

| Topic | Exercise | New idea |
|---|---|---|
| **01_intro** | intro1 | the loop: read, edit, save; a failing `assert` shows both values |
| | intro2 | reading a compile error: code, file, line, column |
| | intro3 | a typed hole (`?1: u64`) marks code you must write |
| **02_variables** | variables1 | `let`, and names must exist before use |
| | variables2 | locals can change without `mut`; `+=` |
| | variables3 | type annotations; when a literal needs a type |
| | variables4 | `const` for fixed values, and naming |
| **03_functions** | functions1 | parameters and return types |
| | functions2 | the last expression is the result; early `return` |
| | functions3 | write a function that calls another |
| **04_numbers** | numbers1 | integer types don't mix; suffixes such as `5u8` |
| | numbers2 | converting with `.to_u64()`, `.to_f64()`; integer and float division |
| | numbers3 | overflow traps: widen first |
| | numbers4 | choosing what happens at the limit: wrapping, saturating, clamping |
| **05_if** | if1 | `if` is an expression; `else if` |
| | if2 | `&&`, `\|\|`, `!`, and guarding a division |
| **06_loops** | loops1 | `for` over `a..b` and `a..=b` |
| | loops2 | `while`, `break` and `continue` |
| | loops3 | `loop` with state and `continue(..)`, `break value` |
| | loops4 | write a stateful loop |
| **07_strings** | strings1 | `"$name"` and `"${expression}"` |
| | strings2 | build text with `push`; there is no `+` |
| | strings3 | `trim`, `split`, `replace`, `contains` |
| | strings4 | `len()` counts bytes; `chars()` walks characters |
| | strings5 | slicing at character boundaries |
| **08_quiz_basics** | quiz1 | everything so far |
| **09_structs** | structs1 | define, build and read; default fields |
| | structs2 | methods and constructors |
| | structs3 | `mut` methods and `..base` |
| | structs4 | tuples and taking them apart |
| **10_enums** | enums1 | variants and exhaustive `match`; `@derive(Copy, Eq, Show)` so tests can compare and print |
| | enums2 | variants that carry data |
| | enums3 | `is`, `\|` patterns and guards |
| | enums4 | matching a tuple; a small state machine |
| **11_options** | options1 | `Option`: `.Some(x)` and `.None` |
| | options2 | `??` and `if x is .Some(v)` |
| | options3 | `let .Some(v) = x else { .. }` |
| | options4 | `?` in a function that returns an `Option` |
| **12_ownership** | ownership1 | a plain parameter borrows; it can't give the value away |
| | ownership2 | `mut` parameters, and `mut` at the call |
| | ownership3 | `move`, and use after move |
| | ownership4 | `.clone()`: when it's needed and when it isn't |
| | ownership5 | `@derive(Copy)` |
| | ownership6 | a view blocks writes while it's in use |
| | ownership7 | returning views and owned values |
| | ownership8 | `linear` values must be used up |
| **13_quiz_ownership** | quiz2 | structs to ownership |
| **14_vecs** | vecs1 | building, `push`, `len`, indexing |
| | vecs2 | indexing traps; `get_view` gives an `Option` |
| | vecs3 | `for x in xs` and `for x in mut xs` |
| | vecs4 | slices as parameters, `xs[1..]` |
| | vecs5 | comprehensions |
| **15_closures** | closures1 | `filter` and `map` with `{ x => .. }` |
| | closures2 | write a function that takes a closure |
| | closures3 | `sort_by`, `cmp`, and `fold` |
| **16_maps** | maps1 | `insert`, `get_view`, a default for a missing key |
| | maps2 | counting: update an entry |
| | maps3 | `Set`, and walking a map |
| **17_failures** | failures1 | `fails` and `fail` |
| | failures2 | passing failures on with `?` |
| | failures3 | a default with `??` |
| | failures4 | `try` / `catch` by variant |
| | failures5 | errors with data; translating one error into another |
| | failures6 | `Result` and `try f()` |
| | failures7 | `defer` |
| | failures8 | `errdefer` |
| **18_quiz_failures** | quiz3 | vecs to failures |
| **19_modules** | modules1 | namespaces and dot paths |
| | modules2 | `pub` and `priv` |
| | modules3 | `priv` fields keep a rule true |
| | modules4 | two packages in a workspace; `deps` |
| **20_generics** | generics1 | a function for any type |
| | generics2 | a generic struct |
| | generics3 | bounds such as `<T: Ord>` |
| **21_traits** | traits1 | define and implement a trait |
| | traits2 | use your own trait as a bound |
| | traits3 | implement a standard trait by hand |
| **22_derives** | derives1 | `Eq`, `Hash`, `Ord`, `Show` in use: map keys and sorting |
| | derives2 | `std.Json` both ways |
| | derives3 | `cli.Command`: arguments from a struct |
| **23_services** | services1 | `needs` |
| | services2 | `provide`, and a clock that stands still |
| | services3 | your own service and layer |
| | services4 | files in memory with `MemFs` |
| | services5 | a layer that wraps another; order |
| | services6 | testing a program's output |
| **24_quiz_services** | quiz4 | modules to services |
| **25_testing** | testing1 | write tests that catch a broken version |
| | testing2 | test failures and edge cases |
| | testing3 | seeded tests |
| | testing4 | property tests with `verify` |
| | testing5 | `requires` and `ensures` |
| | testing6 | refined types |
| | testing7 | model checking |
| **26_concurrency** | concurrency1 | `scope`, `fork` and joining |
| | concurrency2 | `all` |
| | concurrency3 | `race` |
| | concurrency4 | `with_timeout` |
| | concurrency5 | channels |
| | concurrency6 | atomics |
| | concurrency7 | `par_map` |
| **27_bytes** | bytes1 | `Bytes` and `b"..."` |
| | bytes2 | finding and slicing without copying |
| | bytes3 | `Reader` and byte order |
| | bytes4 | checking UTF-8 from outside |
| **28_performance** | performance1 | hidden clones, and a budget that catches them |
| | performance2 | reusing buffers |
| | performance3 | `@overflow(wrap)` for a hash |
| **29_ffi** | ffi1 | calling a C function |
| | ffi2 | passing a struct to C |
| **30_capstones** | capstone1 | a log summary: parsing, maps, typed failures |
| | capstone2 | a to-do store: JSON, files, services |
| | capstone3 | a calculator: a recursive enum and a parser |
| | capstone4 | a message format: bytes, contracts, a property test |