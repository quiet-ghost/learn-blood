The cook was waiting for an order that would never come. An empty channel only means "nothing
yet", because a sender might still be on the way. close is how the sending side says it has
finished: recv then hands out what is left and fails with ChannelClosed, and the loop can end.
