Text in double quotes is a str, however short, and push_byte takes one u8. A str may be any
number of bytes, so Blood will not pick one out for you. Say which byte: a number such as 13,
or a character in single quotes. To add several, push_bytes and push_str take them all.
