A lookup can miss, so its result is an `Option` and can't be used as a number until the miss is
dealt with. `??` suits a case where some value is right when there is none. `if ... is` suits a
case where the two outcomes do different things. The choice of fallback is yours, not Blood's.
