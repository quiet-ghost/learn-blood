guide: traps

What: the operating system stopped the program, for example for using memory it may not.
Why: none of Blood's own checks caught it, so there is no trap code saying what went wrong.
Look for: the signal in the output, and any code that calls C or uses raw pointers.

---
A trap such as "bounds_check" is Blood stopping your program on purpose and naming the
mistake. A crash is different: the program did something the system would not allow, or was
ended from outside. The signal says what kind: SIGSEGV is a bad memory access.

Code that can do this:
- C code called through "extern service". Blood cannot check what C does: a wrong
  declaration, a pointer that C keeps after Blood has freed it, or a bug in the C itself.
- Reading or writing through "std.ffi.Ptr" or "std.ffi.MutPtr" with "std.Unsafe": nothing
  checks that the address is good.
- Recursion that runs out of stack also ends this way. The report may then say
  "possible stack overflow".

The first two need an "ffi" entry in "package.blood". If your program has neither and does
not recurse deeply, the cause may be outside your code: a bug in Blood or its library, or
the system ending the program, for instance when memory runs out.

How to find it:
- Run one test alone with "blood test -k NAME".
- Add "dbg(..)" lines to see how far it gets.
- Compare each "extern service" line with the C function it names.
- Try "blood test --asan", which can point at the bad memory access.
