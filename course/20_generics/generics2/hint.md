The tests write `History<u64>`, but `History` takes no type argument yet.
Start with the struct: give it a type parameter and use it for what the `Vec` holds.
Then each function needs `<T>` after its name, and `History<T>` wherever it now says
`History` as a type. Every `u64` that meant "an entry" becomes `T`.
The count is still a `u64`, whatever is stored.
