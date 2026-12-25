`Settings` had no way to or from text until `@derive(std.Json)` wrote one from its fields.
Decoding checks as it reads: text without a volume is refused with `std.json.Bad`, so later
code never holds a half-filled value. `muted` may be absent because it has a default.
