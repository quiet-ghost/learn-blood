guide: ownership

What: what follows `mut` is not one definite place that could be changed.
Why: `mut` means the function changes your value, so Blood must know which value that is.
Look for: the expression after `mut`, such as a whole `if` with a value in each branch.

---
Wrong: the list to change is chosen inside the argument.

    fn extend(mut list: Vec<u64>) { list.push(2) }

    let low: Vec<u64> = [0]
    let high: Vec<u64> = [1]
    extend(mut if wide { high } else { low })

Right: choose first, and pass a named value in each case.

    if wide { extend(mut high) } else { extend(mut low) }

The same happens with a whole "match" there, and with a piece of text such as
"word[0..2]". A local, a field and an item such as "list[0]" are places.

Ways out:
- Write the call once in each branch.
- Store the value you want changed in a "let", and pass that name. Changes then go to the
  new name.
