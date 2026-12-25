# Traits

A trait is a list of functions that different types can each provide in their own way. It lets
you write code once against what a type can do, instead of once for every type.

## Define and implement

`Self` in a trait stands for the implementing type. A function whose first parameter is `Self`
can be called as a method.

The trait is the promise, and each `impl` keeps it for one type. Code that relies on the promise
never needs to know which types exist.

```blood
trait Sound {
    fn sound(animal: Self) -> str;
}

struct Dog {}

struct Duck {}

impl Sound for Dog {
    fn sound(_dog: Dog) -> str { "woof" }
}

impl Sound for Duck {
    fn sound(_duck: Duck) -> str { "quack" }
}

test "each type answers for itself" {
    assert Dog {}.sound() == "woof"
    assert Duck {}.sound() == "quack"
}
```

## A trait as a bound

A generic function bounded by a trait works for every type that implements it, including types
written later.

```blood
fn twice<T: Sound>(animal: T) -> str {
    let once = animal.sound()
    "$once $once"
}

test "one function for every animal" {
    assert twice(Dog {}) == "woof woof"
    assert twice(Duck {}) == "quack quack"
}
```

An `impl` must write every method the trait requires. Leave one out and the `impl` is refused.

Without the bound, the body of `twice` is refused: a plain `T` promises nothing, so there is no
`sound` to call. With it, a caller whose type has no `impl Sound` is refused at the call.

## Trait or enum?

All items of a `Vec<T>` have one type, so a bound does not let you mix dogs and ducks in one list.
Use an enum when you know all the cases and want them side by side: `match` then makes you handle
each one. Use a trait when new types should be able to join without changing the code that uses
them.

## Standard traits

`==` goes through `std.Eq`, the ordering operators through `std.Ord`, and text through `std.Show`.
`@derive` writes them field by field. Write one yourself when that isn't what you want.

```blood
struct Plate {
    text: str
}

// Plates that differ only in spaces are the same plate.
impl std.Eq for Plate {
    fn eq(a: Plate, b: Plate) -> bool { a.text.replace(" ", "") == b.text.replace(" ", "") }
}

struct Floor {
    number: u64
}

impl std.Show for Floor {
    fn show(floor: Floor, mut out: str) {
        out.push("floor ")
        out.push_u64(floor.number)
    }
}

test "operators and text use your impl" {
    assert Plate { text: "AB 12" } == Plate { text: "AB12" }
    assert Plate { text: "AB 12" } != Plate { text: "AB 13" }
    let top = Floor { number: 9 }
    assert "$top" == "floor 9"
}
```

An `impl` must be in the package that declares the trait or the type, so that two other packages
can't each give the same type a different meaning.

## One rule, used everywhere

Operators and methods that use a trait all go through the same `impl`, so a type can't be sorted
one way and compared another. Keep your own versions consistent: if a type has both `Eq` and
`Ord`, `cmp` should answer `.Equal` exactly when `==` is true.

`Hash` has to agree with `Eq` too. A derived `Hash` next to your own `Eq` still goes by the
fields, so a map or set may not find a key that `==` calls equal. Blood doesn't check this.

Read next: `blood guide language`
