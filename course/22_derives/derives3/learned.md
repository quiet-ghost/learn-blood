With no attributes, `text` and `copies` were required `--name` options, so a bare `Flour` or a
`-c` meant nothing. The struct is the description of the command line: parsing, error messages
and `--help` are all derived from it, so they can't drift apart.
