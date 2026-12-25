Each round needs what the last one left: the digits still to add and the sum so far. Those
two are the whole state of the job, and naming them decides most of the loop. `break value`
makes that value the result of the loop, ready to be the result of the function. Stopping
when no digits are left also covers 0, which takes no rounds.
