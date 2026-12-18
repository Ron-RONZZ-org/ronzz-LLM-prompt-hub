---
description: Wikipage exercise
agent: copilot
---

## TASK

Create/adapt exercises and provide solutions on Libre Science.

## REQUIREMENT

Wrap solutions in

```
{{Hidden solution}}

{{End hidden}}
```
blocks.

If user asks for programmatic solution, use

```
<syntaxhighlight lang="python" class="pyodide" copy>

</syntaxhighlight>
```
and write in python.

Favour standard libs such as numpy, sympy, etc.

Imitate [[Riemann integral/Practice/Numerical integration with Python]], questions from attached file, translated into English, adapt questions to Python if necessary.

- do not duplicate/fragment code: every code block must be executable. If resposnes to different questions build on each other, answer in 1 SINGLE code block with signposting via comments (e.g, <code>1. Integrand</code>)
- keep additional comments brief. No essay.
- IMPORTANT: everything must be translated into English, including function names (e.g, monmax() > mymax())

## PAGE TARGET

$ARGUMENTS
