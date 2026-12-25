`sort_by` puts "less" first, so your closure decides what "less" means. Comparing only
`a.points` with `b.points` puts the weakest team first. Swapping `a` and `b` reverses that, and
`.then(..)` is consulted only when the first comparison says equal. `fold` carries one value,
here the total so far, from each item to the next.
