# Concurrency

A program that waits for one slow thing at a time is often idle, and one processor core is often
not enough. Concurrency splits the work into tasks. The hard part is not starting them: it is
knowing when they are over, what became of their results, and who else is touching the same data.
Blood's rules are there to answer those three.

## Tasks end with their block

Tasks are started inside a block, and the block does not end until they all have. No task is left
running unnoticed, and a task may safely read the local variables around it. A function that runs
tasks says so with `needs { std.tasks.Tasks }`.

`fork` starts a task inside a `scope` and returns a handle. `join_ok` waits for a task that cannot
fail and gives its result. A handle is `linear`: join it or `cancel` it, so that no result goes
missing unnoticed.

```blood
fn both_squares(a: u64, b: u64) -> u64 needs { std.tasks.Tasks } {
    scope {
        let left = fork { a * a }
        let right = fork { b * b }
        left.join_ok() + right.join_ok()
    }
}

test "two tasks, two results" {
    provide { std.tasks.Tasks.Deterministic } {
        assert both_squares(3, 4) == 25
    }
}
```

Fork everything first, then join. Joining one task before forking the next runs them in turn.

## all, race and time limits

- `all` waits for every arm and gives a tuple, in the order written. If one arm fails, the others
  are cancelled and the failure goes to the caller.
- `race` gives the result of the arm that finishes first and cancels the rest.
- `with_timeout` cancels a block that is too slow and fails with `std.tasks.Timeout`.

Cancelling does not kill a task. It is a request: the block throws that task's result away, but
still waits for it to end. Code that is busy computing runs to its end. `std.tasks.sleep` fails
with `std.tasks.Cancelled`, so a task can stop there. `std.sys.Clock.sleep` has no way to report
it, and the lines after it still run. Don't count on cancelling to stop a change from happening.

`std.tasks.SimClock` lets sleeps pass in pretend time, so a test of slow things is quick and gives
the same answer every run.

```blood
fn pause_then(ms: i64, word: str) -> str needs { std.sys.Clock } {
    std.sys.Clock.sleep(std.time.millis(ms))
    word.clone()
}

test "waiting for all, for one, and not too long" {
    provide { std.tasks.Tasks.Deterministic, std.tasks.SimClock } {
        let (first, second) = all { pause_then(30, "tick"), pause_then(10, "tock") }
        assert "$first $second" == "tick tock"

        let winner = race { pause_then(30, "hare"), pause_then(10, "tortoise") }
        assert winner == "tortoise"

        let late = try {
            with_timeout(std.time.millis(5)) { pause_then(50, "reply") }
        } catch {
            std.tasks.Timeout {} => "gave up"
        }
        assert late == "gave up"
    }
}
```

## Sharing data

Two tasks that change the same variable can overwrite each other's work, only now and then. Blood
refuses it (`worker_violation`). The simplest way out is not to share: let each task return its
own result and combine them after joining. When they must share, use something built for it:

- A channel passes values from task to task. `send` puts one in; `recv` takes one out, and waits
  when there is none. A channel is `linear`, so `release` it when you are done.
- An atomic is a number or `bool` that changes in one step.
- `std.sync.Mutex` lets tasks take turns with anything bigger.

An empty channel does not mean the work is over: a sender may be on the way. So a receiver waits
until the channel is closed, and forgetting `close` leaves it waiting for ever. After `close`,
`recv` hands out what is left and then fails with `std.sync.ChannelClosed`.

```blood
test "send, close, then receive" {
    let pipe: std.sync.Channel<u64> = std.sync.Channel.new(0)
    let _ = pipe.send(4)
    let _ = pipe.send(9)
    std.sync.Channel.close(pipe)
    let sum: u64 = 0
    loop {
        let n = try { pipe.recv()? } catch { std.sync.ChannelClosed {} => break }
        sum += n
    }
    std.sync.Channel.release(move pipe)
    assert sum == 13
}

test "an atomic counter" {
    let hits = std.sync.Atomic.new(0u64)
    let _ = hits.fetch_add(2, std.sync.Ordering.SeqCst)
    let _ = hits.fetch_add(3, std.sync.Ordering.SeqCst)
    assert hits.load(std.sync.Ordering.SeqCst) == 5
}
```

`Channel.new(0)` has no size limit. `Channel.new(8)` holds at most eight values, and `send` then
waits for room, so something has to be receiving before you join the sender.

## The same work on every item

`par_map` applies a closure to every item and returns the results in order. `par_for` does the
same when there is nothing to return. The calls themselves may run in any order, so each one should
stand on its own. Splitting work has a cost: it pays off for big jobs, not for tiny ones.

```blood
test "results keep the order of the items" {
    provide { std.tasks.Tasks.Deterministic } {
        let tripled = std.tasks.par_map([1u64, 2, 3]) { n => n * 3 }
        assert tripled == [3, 6, 9]
    }
}
```

## Which tasks layer

`Tasks` is a service, so `main` or a test chooses how tasks run:

- `std.tasks.Tasks.Deterministic` schedules them the same way on every run. It is for tests: in a
  built program it runs each fork to its end before going on.
- `std.tasks.PoolTasks` runs them on real threads. A package with a `caps` list in package.blood
  must include `.Scheduler` to use it.

Read next: `blood guide concurrency`
