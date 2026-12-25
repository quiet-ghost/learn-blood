1: ask `std.sys.Fs.exists` first. Then `std.sys.Fs.read_text` and `std.json.decode<Board>`.
2: `std.json.encode` gives the text, and `std.sys.write_text` writes it.
All of these except `encode` can fail, so each needs its `?`.
3: `for task in mut board.tasks` lets you change a task. Return as soon as you have
found it, so that reaching the end of the loop means there was no such task.
