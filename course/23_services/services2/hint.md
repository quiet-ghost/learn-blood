A test is allowed to `provide`. Put the whole body of the test inside one block:
    provide { std.sys.Stdio.Null } {
        ...
    }
The test calls `advance` on a layer by name. That is the layer to provide.
