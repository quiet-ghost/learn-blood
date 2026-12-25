A parameter can only be read unless it says `mut`, so a function can't change your value
without its signature admitting it.
`Oven { fan: true }` is a complete new oven: every field not named gets its default, silently.
`..old` takes those fields from an existing value, which is what "the same, but" means.
