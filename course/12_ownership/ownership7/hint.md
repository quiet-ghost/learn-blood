Look only at the return types. For each, ask whose text comes back.
Text the caller already owns can be lent: `view str`.
Text made inside the function has to be handed over: `str`. A copy would not help there.
