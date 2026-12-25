Each new pixel depends on its old value alone, so the calls can run in any order, on any
thread. par_map still returns the results in the order of the items. A closure that changed
something outside itself would be refused, for the same reason as a shared counter.
