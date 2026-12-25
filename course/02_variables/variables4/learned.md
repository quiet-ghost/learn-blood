The tests read `ENTRY_FEE` and `HOURLY_RATE`, and nothing declared them. A `const` sits
outside every function, so the function and the tests see the very same value. A name also
says what a bare 2 or 3 is for, and a new price is changed where it is declared.
