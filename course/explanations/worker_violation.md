guide: concurrency

What: a task that runs beside others was given something it may not safely share.
Why: two threads changing one value at once give results that differ from run to run.
Look for: what the `fork` or parallel closure uses from outside, above all what it changes.

---
Work started with "fork", "par_for", "par_map" and the like may run at the same time as
other work. It may read what is around it, but not change it.

Wrong: every piece of the work adds to one shared list.

    let seen: Vec<u64> = []
    let items: Vec<u64> = [1, 2, 3]
    std.tasks.par_for(items) { x => seen.push(x) }

The same code covers a task that captures a "linear" value, or a service, layer or C
library that only one thread may use.

Ways out, and what each costs:
- Let each piece of work give back a value, and put the values together afterwards. There
  is no sharing at all, which is usually the simplest.
- A type from "std.sync" made for sharing: real sharing, with waiting and more care.
- A channel: tasks pass values along, and someone must close it.
