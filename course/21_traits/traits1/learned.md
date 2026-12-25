`Book` had an `impl Label` and `Film` had none, so there was no `label` to call on a film. A
trait only names the ability; each type gets it from its own `impl`, which is why two types can
answer the same call using fields the other doesn't have.
