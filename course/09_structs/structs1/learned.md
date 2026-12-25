Every use of a field is checked against the struct's declaration, so a field has to be declared
before anything can set or read it. A field without a default must be given wherever the struct
is built. A default is for the usual case: those places may leave it out and stay correct.
