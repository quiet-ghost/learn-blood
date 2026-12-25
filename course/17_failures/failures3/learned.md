Neither function may fail, so passing a failure on with `?` was no option. `??` settles it
on the spot with another value, and a chain is tried from the left until something works.
Settling for 30 while ignoring `shared` compiles: only a test can tell you about that.
