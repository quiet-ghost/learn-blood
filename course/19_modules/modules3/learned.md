`collect` added to `level` from outside the barrel's namespace, where nothing made it stop at
`capacity`. A private field can only be written at home, so one method there can hold the limit
and no caller can forget it.
