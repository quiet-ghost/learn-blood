guide: effects

What: a layer does not match its service: a function is missing, or one is not declared.
Why: callers know only the service, so every layer must offer exactly what it lists.
Look for: the function named in the message, in the `service` and in the `layer`.

---
Wrong: the service lists "ring" and "hum", and the layer has only one of them.

    service Bell {
        fn ring() -> u64;
        fn hum() -> u64;
    }

    layer Bell.Brass: Bell {
        fn ring() -> u64 { 1 }
    }

Usual causes:
- A function added to the service and not to every layer.
- A misspelt function name in the layer, which then counts as one the service lacks.
- A helper function written inside the layer.

Ways out:
- Write the missing function in the layer.
- Rename or remove the extra one. A helper can be an ordinary "fn" outside the layer.
- Change the service, if it lists something nobody needs: every layer changes with it.
