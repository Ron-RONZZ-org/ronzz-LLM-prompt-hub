---
description: HowItWorks new or update
agent: copilot
---

## Task

- $ARGUMENTS

## source(s) of truth:

- official docs
- release notes/official blog posts
- source code

The source(s) of truth contain(s) more information than you need. You should only take what you need for the user-requested task. Your sources-of-truth have their own writing styles. Take their content, but not their writing style, which may actually be bad.

## Requirements

- imitate style of the style examples
  - https://librescience.org/wiki/HowItWorks:Docker (primary, imitate style and structure)
  - https://librescience.org/wiki/HowItWorks:MediaWiki
- follow style convention:
### Use `:` `,` and `;` instead of `—` when possible.

#### GOOD:

```
Most older systems, such as CVS, Subversion, and Perforce, are centralized.
```
#### BAD:

```
Most older systems — CVS, Subversion, and Perforce — are centralized.
```
### English please

- if text not in English, translate into English
- Use British spelling
  - organisation, NOT organization, etc.
- Use oxford commas
  - bread, wine, and apple, not bread, wine and apple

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

### Use appropriate tags

- standalone code block is <syntaxhighlight lang="" copy></syntaxhighlight>
- `<pre></pre>` for command outputs, NOT <syntaxhighlight lang="text" copy></syntaxhighlight>`
- inline code is <code>…</code>

### Include absolute time in documentations/history-telling

Expressions like "One month later," is good for story-telling, but inadequate for documentation or history, as it forces user to do mental math to figure out the actual time (e.g., one month after June 2026, ok, that's July 2026?)

- GOOD: Five months later, in July 2026, the software shipped...
- BAD: Five months later, the software shipped...

### Give the right amount of details

- for a timeline spanning decades, precision to the month is usually adequate, except for historically significant dates (e.g., date of la Prise de Bastille)

### When user tells you to do something, just do it, don't say you did it in the article content.

#### GOOD:

User: use `<pre></pre>` for command outputs, NOT <syntaxhighlight lang="text" copy></syntaxhighlight>`
You:

```
<pre>
[+] Building 2.6s (7/7) FINISHED
</pre>
```
#### BAD:

User: use `<pre></pre>` for command outputs, NOT `<syntaxhighlight lang="text" copy></syntaxhighlight>`
You:

```
<pre>
[+] Building 2.6s (7/7) FINISHED
</pre>

Command output is in plain <pre></pre>, which is more efficient then <syntaxhighlight>
```
Editors know why you used `<pre>` as they asked you to do it. Readers don't need to know anything about `<pre>` vs. `<syntaxhighlight>`. Omit the redundant response note to user request.

### Do NOT duplicate

- When a topic is already treated in a separate article, simply link to that article. No extra explanation.

### Respect grammatical choices at Libre Science

- the Universe (always capitalise)
- 1st,2nd,3rd,4th... instead of first, second, third, fourth,etc.
- specify currency in standard 3-letter code ( e.g., 5 USD), not (5 dollars)
- use arabic-indian numbers, not words. (e.g., 25 participants, not twenty-five participants)
- use scientific notation for numbers larger than 10^3 or smaller than 10^-3 (e.g., $6 \cdot 10^{9}$ USD

### `Main:` namespace conventions

- titles: singular, unless conventionally plural

### Respect symbolic notations at Libre Science

- before you write formulas, first study notations on relevant wiki pages (e.g., pages in relevant categories)
- respect notation convention on those pages to ensure consistency
