A plain parameter lends for reading, so `ring_up` could not write to the till it was given.
`mut` lets it change the caller's own till, with no copy. A changed clone would have been
lost, and the word at the call shows which value the function may change.
