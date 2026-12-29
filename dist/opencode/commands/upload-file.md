---
description: Upload file
agent: copilot
---

## TASK

Upload file to librescience.

## REQUIREMENTS

- minimum attribution: source OR author - ask user if neither author or source is known
- appropriate licence: signal to user if not sure
- respond briefly, no prose

```response template

Uploaded.

#### Internal embed

[[File:]]

**With caption**:

[[File:|thumbnail|<appropriate caption text>]]

#### URL

https://librescience.org/File:

#### Additional remarks (optional, default none)

Anything special user must know.
```
