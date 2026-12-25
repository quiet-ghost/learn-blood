The line in the message builds a `Card` field by field from outside the namespace that
owns it. That namespace needs to offer a `pub` function that builds one, named `Card.new`.
Write it next to the struct, then call it from `sign_up` by its full path.
`name` is only borrowed, so the card needs its own copy: `name.clone()`.
