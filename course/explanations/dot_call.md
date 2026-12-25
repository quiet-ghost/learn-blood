guide: std

What: the code asks for `something.name`, and nothing by that name is found on that something.
Why: a dot call looks only there, so it cannot pick up something else by accident.
Look for: both names in the message: what stands before the dot, and the one after it.

---
What stands before the dot may be a value, a service or a path into a package.

Wrong: a name from another language.

    let n = title.length()

Right:

    let n = title.len()

Usual causes:
- A misspelled method name, or one from another language, such as "unwrap" on an "Option".
- A function meant as a method but declared without the type's name and a dot in front.
- A field that holds a function, called straight after the dot. Store it with "let"
  first, then call that name.
- The value is not the type you think, such as an "Option" that still wraps what you want.
- An operation that the service doesn't declare. Only what is listed inside "service"
  can be called on it.
- A type from another package that isn't listed under "deps" in "package.blood".

Ways out:
- Use a name that exists. To see what built-in types offer, such as "str", "Vec" and
  "Map", run "blood guide std".
- Call an ordinary function with the value inside the parentheses.
- Add the method, the operation or the dependency that is missing.
