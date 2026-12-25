Dividing whole numbers drops the fraction, so 9 stars from 2 reviews was already 4 before
`.to_f64()` ran. Converting afterwards can't bring back what the division threw away.
The types of the two sides decide which division you get: convert first, then divide.
