`len()` counts the bytes of the UTF-8 form, and a letter such as `ü` takes two. For plain
English letters bytes and characters agree, so the mistake hides until a name with an accent
turns up. When you mean characters, walk `chars()`. When you mean storage size, use `len()`.
