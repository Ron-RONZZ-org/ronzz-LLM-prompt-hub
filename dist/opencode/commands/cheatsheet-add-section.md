---
description: Cheatsheet add section
agent: copilot
---

## Task

- Add a section on {{page#section}}

  - topic: $ARGUMENTS

## Requirements

- imitate style of existing content on the page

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

- be brief: a cheatsheet is not a tutorial. it is supposed to provide a quick-reference to people who already have experience with a software but not yet familiar enough with the syntax to recall everything from the back of their mind
- usage examples first, do not overexplain: a line of code is worth 100 words of explanation
- think of the user: do not try to document everything. focus on common usages users genuinely need day-to-day. if there are some advanced usage that may be interesting, create a "== For more ==" section recommending further resources.

## source(s) of truth:

- Official docs

The source(s) of truth contain(s) more information than you need. You should only take what you need for the user-requested task. Your sources-of-truth have their own writing styles. Take their content, but not their writing style, which may actually be bad.
