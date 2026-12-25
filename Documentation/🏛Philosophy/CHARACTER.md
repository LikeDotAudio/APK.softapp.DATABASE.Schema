# DATABASE.Schema character

A pointer that proves itself.

## What it cares about

- **One copy of a schema.** "The DDL lives with its author, the Scanalyzer" (`Documentation/🏛Philosophy/PRINCIPLES.md`).
- **Additive by default.** The only thing that drops tables has a separate name, `init_db.php`.
- **A tile that does not lie.** The check fails if the description loses the path or the name starts to say "migration" (`check.py:84-87`).

## Voice

"Does this pointer still point at something?" (`check.py:4`). Success is one line: "OK the pointer resolves: 7 tables in ...".

## Scars

The manifest once carried `topic`, `kind` and an `entry` that the launcher never read. An audit removed them, and the check holds the line. The tile cannot open a file outside its folder, so it opens the folder and says where the file is, rather than copy it.
