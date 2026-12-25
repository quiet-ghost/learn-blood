Each thing that is held needs its own `errdefer`.
Where you put it matters: it should be in place only once that thing really is held.
