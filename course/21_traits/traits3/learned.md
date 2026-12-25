`cmp` is the whole ordering rule of a type: `<`, `>` and `sort` all ask it, so they can't
disagree. Swapping the two values in a comparison reverses that key, which puts high urgency
first while tickets still go up, and `then` looks at the ticket only on a tie.
