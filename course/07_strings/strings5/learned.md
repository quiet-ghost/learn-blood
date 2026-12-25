Slice positions count bytes, and a fixed number can land inside a character. Blood stops there
with `utf8_boundary` rather than make text that isn't valid. It depends on the data, so only
some messages showed it: move a computed position to a boundary before cutting.
