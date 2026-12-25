One `paint` is asked to go to two fields, and the caller wants to keep it as well.
A clone inside the function can't give the caller its colour back.
All three parts of a `Colour` are numbers, so the type itself can be `Copy`.
