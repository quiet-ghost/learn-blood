`u64` was written into `History`, though nothing it does depends on what an entry is. With a
type parameter each `History<..>` still holds exactly one kind of value, and Blood checks it,
while the code is written once. The count stays a `u64`: it counts entries, whatever they are.
