`width * height` was worked out as a `u16`, which stops at 65535, and 640 * 480 is far past
that. Converting the product came too late: both sides need the room before `*` runs.
The trap did you a favour. A screen with a wrong, small number of dots would have been much
harder to notice than a program that stops at the line that went wrong.
