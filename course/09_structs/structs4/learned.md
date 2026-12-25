A tuple carries several results at once without declaring a type for them. Its parts have only
positions, no names, so two numbers taken apart in the wrong order still compile. That is fine
close to where it is made; for values that travel further, a struct with named fields is safer.
