`push_front` never looks inside an item, yet its first line asked for `str`, so numbers and
tables were refused. A type parameter stands for any one type: the queue and the new item must
still match, and there is one function to maintain instead of a copy per type.
