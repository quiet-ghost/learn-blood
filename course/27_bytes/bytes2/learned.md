find_byte gives the position of the = itself, so a slice that starts there still holds it.
"Not found" is the end of the range, which looks like any other position: line[at..] is then
empty, but one step further would trap. Neither slice copies a byte of the line.
