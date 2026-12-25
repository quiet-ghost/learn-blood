guide: testing

What: a property test found an input for which the rule it checks is false.
Why: examples only try what you thought of. A property is tried on many made-up inputs.
Look for: the input or steps Blood reports, and what the rule says should hold for them.

---
A property test states a rule that must hold for every input, and Blood makes up the
inputs. When one breaks the rule, Blood tries to shrink it to a small one.

Wrong: the rule claims too much, since it is false for 0.

    fn halved(n: u64) -> u64 { n / 2 }
    test "halving" {
        verify.property(seed: 1, trials: 200) { mut t =>
            let n = t.pick(10)
            t.show("n", n)
            halved(n) < n                // 0 / 2 is not below 0
        }
    }

The report names the trial and the values that were drawn or the steps taken.

How to use it:
- Call your function by hand with that input, in an ordinary test.
- Look for edge cases: 0, empty, the largest value, repeated items.
- Fix the function. Change the rule only if the rule itself claims too much.
