guide: language

What: a `let` uses a pattern that might not fit the value, and says nothing about that case.
Why: if the pattern did not fit, the names it declares would have no value.
Look for: the pattern on the left of the `=`, and the other shapes the value can have.

---
"Refutable" means "can fail to match".

Wrong: the shape may be a ".Dot", and then there is no radius.

    enum Shape { Dot, Circle(u64) }

    fn width(s: Shape) -> u64 {
        let .Circle(radius) = s
        radius * 2
    }

Ways out:
- Give the "let" an "else" block for the other shapes. It keeps the code after it flat,
  and the block has to leave: "return", "fail", "break" or "continue".
- Use "match", with an arm for each shape. You can carry on afterwards.
- Use "if" with "is", which runs its block only when the pattern fits.
