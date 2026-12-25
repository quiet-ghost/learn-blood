The body used bed_length, bed_width and gate, but nothing brought them into the function.
Values arrive through parameters, matched by position: the first one goes to the first name.
With every type on the first line, Blood checks each call before anything runs. It can't tell
that a width and a gate, both u64, were passed the wrong way round: that order is up to you.
