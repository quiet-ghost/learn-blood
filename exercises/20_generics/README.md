# Generics

A generic function or struct is written once and used with many types. Without them you would
copy the code for each type, and a bug fixed in one copy would live on in the others.

## A function for any type

A type parameter goes in angle brackets after the name. The caller's values decide what it is.

```blood
fn later_of<T>(move first: T, move second: T) -> T {
    second
}

test "one function, two types" {
    assert later_of(1u64, 2) == 2
    assert later_of("tea", "cake") == "cake"
}
```

A bare number doesn't choose a type for `T`, which is why one of them has a suffix.

One `T` stands for one type per call: `later_of(1u64, "cake")` is refused. A function that takes
two unrelated types needs two parameters, `<A, B>`.

## A generic struct

A struct takes a parameter in the same way. Functions that work on it declare the parameter too.

```blood
struct Labelled<T> {
    label: str
    value: T
}

fn Labelled.named<T>(item: Labelled<T>, label: str) -> bool {
    item.label == label
}

test "the same struct holding different things" {
    let height: Labelled<u64> = Labelled { label: "height", value: 180 }
    let lit: Labelled<bool> = Labelled { label: "lit", value: true }
    assert height.named("height")
    assert !lit.named("height")
    assert height.value == 180
    assert lit.value
}
```

`Labelled<u64>` and `Labelled<bool>` are different types, so a function that asks for one can't
be handed the other. `Vec<u64>`, `Option<str>` and `Map<str, u64>` are generic types you have
already used.

An empty value has nothing to tell Blood what `T` is, so write the type on the `let`, as in
`let names: Vec<str> = []`.

## Bounds

With no bound, a `T` can be passed on, but not looked into: Blood can't know that whatever you
call it with has an order, or a way to be written as text. A bound says what every `T` must be
able to do, and the body may then use it.

| Bound      | Allows                              |
|------------|-------------------------------------|
| `Eq`       | `==` and `!=`                       |
| `Ord`      | `<`, `<=`, `>`, `>=` and sorting    |
| `std.Show` | putting the value into text         |
| `std.Clone`| making a copy with `.clone()`       |

```blood
fn rising<T: Ord>(first: T, second: T, third: T) -> bool {
    first < second && second < third
}

fn framed<T: std.Show>(value: T) -> str {
    "[$value]"
}

fn twin<T: std.Clone>(value: T) -> Vec<T> {
    [value.clone(), value.clone()]
}

test "bounds let the body use the value" {
    assert rising(1u64, 2, 3)
    assert !rising("b", "a", "c")
    assert framed(7u64) == "[7]"
    assert framed("seven") == "[seven]"
    let words: Vec<str> = twin("ho")
    assert words == ["ho", "ho"]
}
```

Two bounds are joined with `+`, as in `<T: Ord + std.Show>`.

The body is checked against the bounds, once. So a missing bound is reported inside the generic
function, even if every caller so far passes numbers. A caller whose type lacks what the bound
asks for is refused at the call.

Ask only for what the body uses: each extra bound shuts out types that would have worked.

Read next: `blood guide language`
