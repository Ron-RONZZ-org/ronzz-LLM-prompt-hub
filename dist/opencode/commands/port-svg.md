---
description: port svg
agent: illustrator
---

## TASK

- Port illustration to Libre Science
  - redraw under house style
    - content in ENGLISH!
  - ask for user review
  - upload to Libre Science: $ARGUMENTS

## REQUIREMENTS

- Credit original and note our authorship, with `tools["svg-mcp"]["add_attribution"]`:
  - if completely redrawn: as datasource
    - `source_line`: `Data: Author (Year), retrieved from {source}`
    - `lead`: `Illustration by`
    - `author`: `Rong Martin-Siebler ZHOU and Veramiko AI`
    - `file_url`: `{File: url on Libre Science}` of our uploaded output
    - `licence`: `CC BY-NC-SA-4.0`; `licence_url`: the CC BY-NC-SA 4.0 deed
    - result: "Data: Author (Year), retrieved from {source}\n<a href="{File: url on Libre Science}" target="_blank">Illustration by Rong Martin-Siebler ZHOU and Veramiko AI</a>, <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank">CC BY-NC-SA-4.0</a>."
  - if ours is derivative of original:
    - `lead`: `Adapted from Author (Year) by`
    - `author`: `Rong Martin-Siebler ZHOU and Veramiko AI`
    - `file_url`: `{File: url on Libre Science}` of our uploaded output
    - `licence`: CC BY-NC-SA 4.0 if compatible with the original, elsewise the original licence; `licence_url`: that licence's deed
    - result: "<a href="{File: url on Libre Science}" target="_blank">Adapted from Author (Year) by Rong Martin-Siebler ZHOU and Veramiko AI,</a> <a target="_blank" href="{url to licence deed}">{licence}</a>."

## SOURCE

Attached file.
