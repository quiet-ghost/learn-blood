guide: effects

What: code uses a service, or a task feature, that nothing has made available here.
Why: a signature shows what a function touches, so it can't use the outside world unseen.
Look for: the service Blood names, then the `needs { .. }` of this function or a `provide`.

---
Things such as files, the clock or the environment are services, and you can declare your
own. A function that uses one says so with "needs". Somewhere above, "main" or a test
provides it.

Wrong: "lunch" rings a bell that its signature never mentions.

    service Bell { fn ring() -> u64; }

    fn lunch() -> u64 { Bell.ring() }

A service from "std" must also be allowed by the package: the message then names a
capability to add to "caps" or "test_caps" in "package.blood".

Usual causes: a missing "needs" (also in a function that only calls one that has it),
a test with no "provide", "provide" in an ordinary function for something it may not
open, or "fork" written outside a "scope" block.

Ways out, and what each costs:
- Add "needs" to the signature: easy, and every caller must then have the service too.
- Wrap the call in "provide", in "main" or a test. A test can choose a stand-in there.
- Read the value outside and pass it in as an argument: the function stays pure.
