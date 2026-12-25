faults += 1 reads the number, adds one and writes it back. Two tasks doing that at once can
both read the same old value, and one fault goes uncounted. Blood refuses to compile it.
Share something made for this, such as an atomic, or let each task return its own count and
add the counts after joining.
