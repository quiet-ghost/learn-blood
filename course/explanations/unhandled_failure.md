guide: effects

What: something here can fail, and the code neither deals with it nor passes it on openly.
Why: a function's signature lists how it can fail, so no error is lost or comes as a surprise.
Look for: the call or `fail` Blood points at, and the `fails { .. }` of the function around it.

---
A function that can fail says so in its signature, with "fails" and the types of error.

Wrong: this can fail, and the signature does not say so.

    struct NoFuel {}

    fn burn(fuel: u64) -> u64 {
        if fuel == 0 { fail NoFuel {} }
        fuel - 1
    }

The same message appears where such a function is called and nothing is done about it.

Usual causes: a call to a failing function with no "?", or a "?" or "fail" in a function
whose signature does not list that error.

Ways out, and what each costs:
- Pass it on: "?" after the call, and the error listed after "fails". Simple, but every
  caller now has the same choice to make.
- "try" with "catch": you decide what each error means.
- "??" with a stand-in value: short, but the reason for the failure is thrown away.

"test" blocks need no "fails": a failure there fails the test.
