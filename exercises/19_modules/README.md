# Modules

Names are grouped in namespaces, and namespaces live in packages. This is how a program is split
up, so that each part can be read on its own and can keep its business to itself.

## Namespaces

Without them every name in a program would have to be different, and nothing would say where a
function belongs. A `namespace` line names everything below it, up to the next one or the end of
the file. There are no imports: inside a namespace use the short name, and from outside write
the full path.

```blood
namespace readme.oven

pub const HOTTEST: u64 = 250

pub fn preheat_minutes(degrees: u64) -> u64 {
    degrees / 20
}

namespace readme.kitchen

pub fn longest_wait() -> u64 {
    readme.oven.preheat_minutes(readme.oven.HOTTEST)
}

test "another namespace is reached by its path" {
    assert longest_wait() == 12
}
```

Two namespaces can each have a function with the same short name, and the path says which one is
meant. A namespace whose name starts with yours can be reached by the rest of its name:

```blood
namespace readme.house.attic

pub fn boxes() -> u64 { 3 }

namespace readme.house

test "the part below this namespace is enough" {
    assert attic.boxes() == 3
    assert readme.house.attic.boxes() == 3
}
```

A namespace has no closing brace. A function added at the bottom of a file belongs to whichever
`namespace` line is last above it, which may not be the one you were thinking of.

## pub and priv

Whatever other code can reach, it will come to depend on, and then you can't change it without
breaking that code. `pub` marks an item or a field that others are meant to use. `priv` keeps it
back. Today an item with neither is public too, but write the one you mean.

A `priv` function, constant or type belongs to its own file, and to other files of the same
namespace in the same package. It hides nothing from code further down the same file.

A `priv` field is different. Any namespace in the package can read it, but only the struct's own
namespace can change it, lend it out as `mut`, or build the struct field by field. Other packages
can't even read it.

## Keeping a rule

If any code may write a field, a rule about it holds only as long as every writer remembers it.
With a private field and public methods the rule is checked in one place, and no other code can
get round it.

```blood
namespace readme.bank

pub struct Purse {
    priv coins: u64
}

pub fn Purse.new() -> Purse {
    Purse { coins: 0 }
}

pub fn Purse.coins(purse: Purse) -> u64 { purse.coins }

pub fn Purse.earn(mut purse: Purse, amount: u64) {
    purse.coins += amount
}

/// Takes the coins only if there are enough of them.
pub fn Purse.spend(mut purse: Purse, amount: u64) -> bool {
    if amount > purse.coins { return false }
    purse.coins -= amount
    true
}

namespace readme.stall

test "the purse never goes below zero" {
    let purse = readme.bank.Purse.new()
    purse.earn(5)
    assert !purse.spend(8)
    assert purse.spend(3)
    assert purse.coins() == 2
}
```

A private field needs a `pub` function that builds the struct, or no other namespace can ever
have one.

## Packages and workspaces

A package is a folder with a manifest, `package.blood`. It is the unit you share: other programs
depend on it and see only what it offers. A workspace groups packages with a `workspace.blood`
file at the top:

```text
Workspace { members: ["app", "bell"] }

Package { name: "app", caps: [], deps: [Dep { name: "bell" }] }
```

`members` says which folders are in the workspace. It does not let one package use another: for
that, the package that uses it lists it in `deps`. Blood needs the entry to find the methods of
the other package's types, so a missing one can show up as "no method".

Use only what a package marks `pub`. `caps` limits what a package's code may touch outside the
program, such as files or the network, and `[]` means nothing.

Read next: `blood guide packages`
