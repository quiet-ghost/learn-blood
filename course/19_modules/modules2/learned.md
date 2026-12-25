`sign_up` built a `Card` field by field from outside the namespace that owns it. With a
private field only that namespace may do so, so "a new card has no stamps" is decided in one
place instead of at every spot that wants a card.
