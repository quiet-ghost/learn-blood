Each hole can become several lines.
`people`: put every name into a `Set`, then ask the set how many it holds.
`regulars`: start with an empty `Vec<str>`, walk the map, and `push` the names that have
enough visits. The list needs its own copy of each name.
