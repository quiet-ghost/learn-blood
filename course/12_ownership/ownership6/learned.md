`initial` was a view: it looked into `message` instead of holding its own letter. Growing text
may move to new memory, leaving a view pointing at the old place, so Blood blocks the write
while the view is still needed. Copy the piece, or finish with it before you write.
