guide: concurrency

What: every task is waiting for something, so none of them can ever continue.
Why: nothing can change any more, and Blood reports it instead of hanging for ever.
Look for: each `recv`, `send` and `join`, and who is supposed to wake it.

---
A task that receives from an empty channel waits until a value arrives or the channel
is closed. A join waits until the other task is over. Two waits can block each other.

Wrong: the parent waits for the task, and the task waits for what the parent sends next.

    let gate: std.sync.Channel<u64> = std.sync.Channel.new(0)
    scope {
        let runner = fork { gate.recv() ?? 0 }
        let got = runner.join_ok()
        let _ = gate.send(got + 1)
    }

Right: send first, then wait.

    scope {
        let runner = fork { gate.recv() ?? 0 }
        let _ = gate.send(1)
        let got = runner.join_ok()
    }

Usual causes: joining a task before doing what it is waiting for, a missing "close", or
sending into a full bounded channel that nobody reads.

Ways out, and what each costs:
- Put each send or close before the wait that depends on it.
- "std.sync.Channel.new(0)" has no size limit, so sending never waits; memory can grow.
- Start the sending and receiving tasks before waiting for either.

When no other task was ever started, Blood may report a timeout instead.
