guide: perf

What: code with a limit on new memory asked for more than its limit allows.
Why: the budget makes a hidden copy or a growing list a failure you notice, not just slowness.
Look for: copies and new values inside the budgeted function and everything it calls.

---
"@budget(max_heap_allocs: 0)" says a function takes no memory from the heap, the store
for things whose size can change.

Wrong: a whole new list is built only to be counted.

    @budget(max_heap_allocs: 0)
    fn even_count(list: [u64]) -> u64 {
        let kept = [x for x in list if x % 2 == 0]
        kept.len()
    }

Right:

    @budget(max_heap_allocs: 0)
    fn even_count(list: [u64]) -> u64 {
        let n: u64 = 0
        for x in list { if x % 2 == 0 { n += 1 } }
        n
    }

Things that usually take heap memory: a clone of a list or long text, "get" on a "Map" or
"Vec" (it copies), building or growing a "Vec" or "Map", and long strings.

Ways out, and what each costs:
- Borrow instead of copying: the original must stay unchanged while you look.
- Change values in place with "mut": the caller's value is altered.
- Make the space once, outside the budgeted part, and reuse it.
- Raise the budget if the memory is really needed.
