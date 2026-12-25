Each rule is an `if` inside the loop, before the line that counts a ticket.
One rule passes over a single number. The other ends the printing.
Keep `number += 1` above them: a `continue` that skips it would leave the loop
on the same number for ever, until the test times out.
