`trim` and `replace` hand back new text and leave the original alone. Calling one without using
its result changes nothing, so chain the calls or keep what they return.
`split` gives the pieces between the separators, ready for a `for`, so there are no positions
to work out by hand.
