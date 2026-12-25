A plain struct can't be compared, hashed, sorted, copied or printed, and keeping seats in a
map and a sorted list needs all of that. `@derive` writes it from the fields, so their order is
part of the meaning: a derived `Ord` compares the first one, and the next only on a tie.
