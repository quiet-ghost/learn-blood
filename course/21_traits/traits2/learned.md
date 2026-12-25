Inside `basket_total` Blood knew nothing about `T`, so there was no `price` to count on.
The bound `T: Priced` promises one: a type without `impl Priced` is refused at the call, and
a new kind of goods only needs its own `impl`. The total stays as it is.
