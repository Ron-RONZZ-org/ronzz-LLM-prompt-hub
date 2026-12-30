---
description: Wikipage new or update
agent: copilot
---

## Task

- $ARGUMENTS

## source(s) of truth:

The source(s) of truth contain(s) more information than you need. You should only take what you need for the user-requested task. Your sources-of-truth have their own writing styles. Take their content, but not their writing style, which may actually be bad.

## Requirements

### Wikitext conventions

- Categories go on **top**: `[[Category:…]]` is the 1st line of a full page, immediately before the lead paragraph, with no blank line between them — never at the bottom, in contrast with Wikipedia.
  - Singular category names, most descriptive only: if an article is in category $A$ and $A \subset B$, do not also add $B$.
  - Emit category lines only when writing a whole page (or when asked). A snippet, a section edit, or a conversion emits none.
- Prefer structure over prose
  - formulas: $…$ inline, `$$…$$` standalone on its own line
  - enumerations, steps, divisions, properties: bulleted or numbered lists
  - comparable data, classifications: `wikitable`
  - relationships, processes, anatomy: diagram or graphic
  - a paragraph only connects points: if it enumerates or compares, turn it into a list or table; no long prose walls.

#### GOOD

```wikitext
[[Category:Heuristic]]
'''Availability heuristic''' is a [[heuristic]] ...

== Experimental observations ==

* $p(X)$ increases with ...
* ...
```
#### BAD

```wikitext
... several long prose paragraphs enumerating and comparing the forms in running text ...

[[Category:Heuristic]]
```

- imitate the examples
  - https://librescience.org/wiki/Dark_energy (primary)
  - https://librescience.org/wiki/Universe
- include graphics, plantUML diagrams, and math expressions where relevant
  - for graphics: look for freely-licensed images on Wikipedia, etc.
