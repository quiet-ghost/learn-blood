`pay` can fail, and the loop used its result as if it always worked. Blood makes every such
call say what happens then. `?` means: stop here and fail the same way, so one unpayable bill
ends `pay_bills` at once. That is allowed because `pay_bills` lists `BankError` too.
