#!/usr/bin/env python3
"""Starts checks that never end, stops each in every way a learner can, and fails if a process survives.

Usage: python3 tests/no_leftovers.py [ROUTE...]

`blood test` runs a test program in a process group of its own, so killing Blood alone leaves an
endless loop running for ever. This works on a copy of the project in a temporary folder, in
pseudo-terminals of its own, and needs only Python 3 and `ps`. Whatever happens, it ends every
process it saw start.
"""

import json
import os
import pathlib
import pty
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time

PROJECT = pathlib.Path(__file__).resolve().parent.parent
# It takes a tenth of a second on a quick machine.
GONE_WITHIN = 5.0
# With the runner killed by SIGKILL, Blood is alone. It ends each test after ten seconds, and runs
# the four of them one after another when the machine is busy.
ALONE_WITHIN = 70.0

SPIN = """
fn spin(n: u64) -> u64 {
    let i = n
    while true { i = i ^ 1 }
    i
}
"""
# Exercises whose package may use what the endless code needs: a clock, or tasks.
PLACES = {
    "sleep": ("26_concurrency", "concurrency3"),
    "tasks": ("26_concurrency", "concurrency7"),
}
EXERCISES = {
    "spin": SPIN + 'test "never ends" { assert spin(1) == 2u64 }\n',
    "several": SPIN + "".join(f'test "loop {n}" {{ assert spin({n}) == 2u64 }}\n' for n in range(1, 5)),
    "sleep": """
fn doze(n: u64) needs { std.sys.Clock } {
    let i = n
    while true {
        std.sys.Clock.sleep(std.time.millis(50))
        i = i ^ 1
    }
}
test "never wakes up" { provide { std.sys.Host } { doze(1) } }
""",
    "tasks": SPIN + """
fn all() -> u64 needs { std.tasks.Tasks } {
    scope {
        let a = fork { spin(1) }
        let b = fork { spin(2) }
        a.join_ok() + b.join_ok()
    }
}
test "busy tasks" { provide { std.tasks.PoolTasks } { assert all() == 2u64 } }
""",
}


def started(pid, said):
    """What tells `pid` from a later process with the same number."""
    try:
        # Unlike the time `ps` prints, this doesn't move when the clock is set.
        return pathlib.Path(f"/proc/{pid}/stat").read_text(errors="replace").rpartition(")")[2].split()[19]
    except (OSError, IndexError):
        return said


def table():
    """Every process: pid -> (parent, state, start time, command line)."""
    text = subprocess.run(
        ["ps", "-A", "-ww", "-o", "pid=", "-o", "ppid=", "-o", "stat=", "-o", "lstart=", "-o", "args="],
        stdout=subprocess.PIPE, env={**os.environ, "LC_ALL": "C"}, check=True,
    ).stdout.decode(errors="replace")
    rows = {}
    for line in text.splitlines():
        part = line.split(None, 8)
        if len(part) >= 8:
            pid = int(part[0])
            rows[pid] = (int(part[1]), part[2], started(pid, " ".join(part[3:8])), part[8] if len(part) > 8 else "")
    return rows


def session(pid):
    try:
        return os.getsid(pid)
    except OSError:
        return None


def below(root, rows):
    """The processes started by `root`, by it or by those it started."""
    found = [root]
    for pid in found:
        found += [child for child, row in rows.items() if row[0] == pid and child not in found]
    return found[1:]


class Watch(threading.Thread):
    """Remembers every process that ever ran below `root`, as (pid, start time).

    A process may start and lose its parent between two looks. It is still in the session of its
    terminal then, which is only ours.
    """

    def __init__(self, root):
        super().__init__(daemon=True)
        self.root, self.seen, self.over = root, {}, False

    def run(self):
        while not self.over:
            self.look()
            time.sleep(0.01)

    def look(self):
        rows = table()
        for pid in below(self.root, rows) + [pid for pid in rows if session(pid) == self.root]:
            if pid != self.root:
                self.seen[(pid, rows[pid][2])] = rows[pid][3]
        return rows

    def alive(self, wanted=None):
        rows = self.look()
        return {
            (pid, start): args for (pid, start), args in list(self.seen.items())
            if (wanted is None or (pid, start) in wanted)
            and pid in rows and rows[pid][2] == start and not rows[pid][1].startswith("Z")
        }


class Terminal:
    """`learn-blood` in a pseudo-terminal, as in a terminal window."""

    def __init__(self, copy, args, env):
        self.root, self.fd = pty.fork()
        if self.root == 0:
            os.chdir(copy)
            os.execve("./learn-blood", ["./learn-blood", *args], env)
        import fcntl, struct, termios
        fcntl.ioctl(self.fd, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 100, 0, 0))
        self.said, self.closing = b"", False
        self.reader = threading.Thread(target=self.read, daemon=True)
        self.reader.start()
        self.watch = Watch(self.root)
        self.watch.start()

    def read(self):
        try:
            while not self.closing:
                if select.select([self.fd], [], [], 0.02)[0]:
                    got = os.read(self.fd, 65536)
                    if not got:
                        return
                    self.said += got
        except OSError:
            return

    def press(self, keys):
        os.write(self.fd, keys.encode())

    def close_window(self):
        # A read in progress would keep the terminal open.
        self.closing = True
        self.reader.join()
        os.close(self.fd)
        self.fd = -1

    def runner(self):
        """The runner itself, below the launcher."""
        rows = table()
        for pid in below(self.root, rows):
            if rows[pid][0] == self.root and "/.learn-blood/bin/learn" in rows[pid][3] and " --db " not in rows[pid][3]:
                return pid
        raise Failed("the runner isn't running", self)

    def kill_left(self):
        """Until two looks in a row find nothing: what is left may just be starting another process."""
        clean = 0
        while clean < 2:
            left = self.watch.alive()
            clean = 0 if left else clean + 1
            for pid, _ in left:
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            time.sleep(0.05)

    def end(self):
        """Cleans up, also after a failure. Only what `Watch` saw is killed."""
        self.watch.over = True
        self.watch.join()
        if self.fd >= 0:
            self.close_window()
        time.sleep(0.2)
        self.kill_left()
        for _ in range(100):
            try:
                if os.waitpid(self.root, os.WNOHANG)[0]:
                    return
            except ChildProcessError:
                return
            time.sleep(0.02)
        os.kill(self.root, signal.SIGKILL)
        os.waitpid(self.root, 0)


class Failed(Exception):
    def __init__(self, why, terminal=None):
        text = re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]", b" ", terminal.said)[-1500:].decode(errors="replace") if terminal else ""
        super().__init__(why + (f"\n--- last output ---\n{text}" if text else ""))


def is_test(args):
    return re.search(r"/(selected|cohort)\.bin( \d+)?$", args) is not None


def looping(terminal, started_after=()):
    """Waits until a test program runs, and answers it, Blood and whatever else runs below the runner."""
    until = time.time() + 30
    while time.time() < until:
        now = {key: args for key, args in terminal.watch.alive().items() if key not in started_after}
        if any(is_test(args) for args in now.values()):
            time.sleep(0.15)
            now = {key: args for key, args in terminal.watch.alive().items() if key not in started_after}
            return {key for key, args in now.items() if is_test(args) or "blood --db" in args}
        time.sleep(0.02)
    raise Failed("no test program was started", terminal)


def expect_gone(terminal, wanted, within=GONE_WITHIN):
    """`wanted` is None for everything that ever ran below the terminal."""
    begun = time.time()
    while True:
        left = terminal.watch.alive(wanted)
        took = time.time() - begun
        if not left:
            return took
        if took > within:
            raise Failed(f"still running {took:.1f} s later: " + "; ".join(f"{k[0]} {a}" for k, a in left.items()), terminal)
        time.sleep(0.02)


class Routes:
    def __init__(self, copy, terminal=Terminal):
        self.copy, self.terminal = copy, terminal
        self.solution = copy / "course/01_intro/intro1/solution.blood"
        self.env = {**os.environ, "TERM": "xterm-256color", "LANG": "C.UTF-8"}
        self.env.pop("NO_COLOR", None)

    def write(self, kind, extra="", path=None):
        topic, name = PLACES.get(kind, ("01_intro", "intro1"))
        path = path or self.copy / f"exercises/{topic}/{name}/{name}.blood"
        path.write_text(f"namespace {name}\n{EXERCISES[kind]}{extra}")
        return name

    def stop(self, kind, args, act, within=GONE_WITHIN, continues=False):
        """Starts a check that never ends, stops it with `act` and answers how long it took to be gone."""
        name = self.write(kind)
        (self.copy / ".learn-blood/progress.json").write_text(json.dumps({"current": name, "done": []}))
        t = self.terminal(self.copy, args, self.env)
        try:
            old = looping(t)
            act(t)
            took = expect_gone(t, old, within)
            if continues:
                t.press("q")
            else:
                expect_gone(t, None, within)
            expect_gone(t, None, max(within, 5.0))
            self.no_scratch()
            return took
        finally:
            t.end()

    def no_scratch(self):
        tmp = self.copy / ".learn-blood/check/tmp"
        left = [p.name for p in tmp.glob(".*blood-tmp-*")] if tmp.is_dir() else []
        if left:
            raise Failed(f"scratch folders were left in {tmp}: {left}")

    # Watch mode.
    def quit(self, kind="spin"):
        return self.stop(kind, [], lambda t: t.press("q"))

    def quit_sleep(self):
        return self.quit("sleep")

    def quit_tasks(self):
        return self.quit("tasks")

    def quit_several(self):
        return self.quit("several")

    def ctrl_c(self):
        return self.stop("spin", [], lambda t: t.press("\x03"))

    def save_again(self):
        return self.stop("spin", [], lambda t: self.write("spin", "// again\n"), continues=True)

    def ten_saves(self):
        def act(t):
            for n in range(10):
                self.write("several" if n % 2 else "spin", f"// save {n}\n")
                time.sleep(0.05 + 0.07 * n)
        return self.stop("several", [], act, continues=True)

    def close_window(self):
        return self.stop("several", [], lambda t: t.close_window())

    def other_exercise(self):
        def act(t):
            t.press("l")
            time.sleep(0.5)
            t.press("j\r")
        return self.stop("spin", [], act, continues=True)

    def reset(self):
        def act(t):
            t.press("x")
            time.sleep(0.3)
            t.press("y")
        return self.stop("spin", [], act, continues=True)

    def check_all_key(self):
        def act(t):
            old = set(t.watch.seen)
            t.press("c")
            second = looping(t, old)
            t.press("q")
            expect_gone(t, second)
        return self.stop("spin", [], act, continues=True)

    def terminated(self):
        return self.stop("spin", [], lambda t: os.kill(t.runner(), signal.SIGTERM))

    def hung_up(self):
        return self.stop("spin", [], lambda t: os.kill(t.runner(), signal.SIGHUP))

    def killed(self):
        """Nobody is left to stop Blood, so Blood's own limit has to end it."""
        return self.stop("several", [], lambda t: os.kill(t.runner(), signal.SIGKILL), ALONE_WITHIN)

    def blood_killed(self):
        """Blood dies without ending its tests, as with `pkill -9 blood`."""
        def act(t):
            # The runner notes what Blood started four times a second (once with `ps`).
            time.sleep(1.5)
            for (pid, _), args in t.watch.alive().items():
                if " --db " in args and not is_test(args):
                    os.kill(pid, signal.SIGKILL)
        return self.stop("several", [], act, continues=True)

    # Commands that print and exit.
    def run_ctrl_c(self):
        return self.stop("several", ["run", "intro1"], lambda t: t.press("\x03"))

    def run_ctrl_backslash(self):
        return self.stop("spin", ["run", "intro1"], lambda t: t.press("\x1c"))

    def run_close_window(self):
        return self.stop("spin", ["run", "intro1"], lambda t: t.close_window())

    def check_all_ctrl_c(self):
        return self.stop("spin", ["check-all"], lambda t: t.press("\x03"))

    def verify(self, act):
        kept = self.solution.read_text()
        try:
            self.write("several", path=self.solution)
            return self.stop("spin", ["verify", "intro1"], act)
        finally:
            self.solution.write_text(kept)

    def verify_ctrl_c(self):
        return self.verify(lambda t: t.press("\x03"))

    def verify_close_window(self):
        return self.verify(lambda t: t.close_window())

    def verify_terminated(self):
        return self.verify(lambda t: os.kill(t.runner(), signal.SIGTERM))

    def fetch(self):
        """Stops a download: an empty package cache, and a `git` that never answers."""
        tools = self.copy / "slow-git"
        tools.mkdir(exist_ok=True)
        (tools / "git").write_text("#!/bin/sh\nsleep 300 &\nwait\n")
        (tools / "git").chmod(0o755)
        (self.copy / "home").mkdir(exist_ok=True)
        env = {k: v for k, v in self.env.items() if not k.startswith("XDG_")}
        env.update(BLOOD_GIT=str(tools / "git"), HOME=str(self.copy / "home"))
        t = self.terminal(self.copy, ["run", "testing4"], env)
        try:
            until = time.time() + 60
            while not any(args.startswith("sleep 300") for args in t.watch.alive().values()):
                if time.time() > until:
                    raise Failed("no download was started", t)
                time.sleep(0.02)
            t.press("\x03")
            return expect_gone(t, None)
        finally:
            t.end()


NAMES = [n for n in vars(Routes) if not n.startswith("_") and n not in ("write", "stop", "no_scratch", "verify")]


def main(names, terminal=Terminal):
    unknown = [n for n in names if n not in NAMES]
    if unknown:
        sys.exit(f"Unknown: {', '.join(unknown)}. There are: {', '.join(NAMES)}")
    folder = pathlib.Path(tempfile.mkdtemp(prefix="learn-blood-test-")).resolve()
    failed = []
    try:
        copy = folder / "a copy"
        shutil.copytree(PROJECT, copy, ignore=shutil.ignore_patterns(".git", ".learn-blood", "__pycache__"))
        subprocess.run(["./learn-blood", "list"], cwd=copy, stdout=subprocess.DEVNULL, check=True)
        routes = Routes(copy, terminal)
        for name in names or NAMES:
            try:
                print(f"ok    {name}: gone after {getattr(routes, name)():.2f} s", flush=True)
            except Failed as why:
                failed.append(name)
                print(f"FAIL  {name}: {why}", flush=True)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    if failed:
        sys.exit(f"{len(failed)} failed: {', '.join(failed)}")
    print("No process survived.")


if __name__ == "__main__":
    # So that cleaning up also happens when this script is told to stop.
    for number in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(number, lambda *_: sys.exit("stopped"))
    main(sys.argv[1:])