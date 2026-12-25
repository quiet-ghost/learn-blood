guide: ownership

What: a value that must be used up exactly once was left behind on some path.
Why: a `linear` value stands for something to finish, such as an open file or a task.
Look for: every way out after the value is made: each `return`, `?`, branch and the end.

---
A "linear" type may not just be dropped. On every path it must be handed on: to a
function that takes it with "move", or returned, or taken apart.

Wrong: reading a field is only a look. The lease is still there at the end.

    linear struct Lease { days: u64 }

    fn term() -> u64 {
        let lease = Lease { days: 30 }
        lease.days
    }

Right, taking it apart, which uses it up:

    fn term() -> u64 {
        let lease = Lease { days: 30 }
        let Lease { days } = move lease
        days
    }

Usual causes: an early "return", "fail" or "?" before the value is finished, a branch
that skips it, or assigning a new value over one that is still unfinished.

Ways out, and what each costs:
- Finish it on each path. Clear, but you repeat the call.
- Hand it to a "defer" right after making it: that runs on every ordinary way out. It
  only works when nothing later needs to take the value.
- Return it, so the caller takes over the duty.
