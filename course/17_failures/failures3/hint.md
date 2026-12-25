`?` passes a failure on, but `port` has to answer with a number every time.
Put a default after the call with `??` instead.
`wait_seconds` never looks at `shared`. Another `??` can try it before settling for 30.
