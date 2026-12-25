`insert` under a key that is already there replaces the value, without any warning, so storing
1 for every vote left every place at 1. A map doesn't add up for you. To count, read what is
there (0 if nothing), then insert that plus one.
