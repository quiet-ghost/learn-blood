A frame is a promise that both sides keep to the byte: the length says where the payload ends
and the check byte exposes damage. Its sum is meant to wrap, where a plain `+` on `u8` traps.
One changed byte always shows, though two changes can cancel out. The property test tries
messages you would not have thought of writing by hand.
