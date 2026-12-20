---
description: summarise article
agent: copilot
---

## TASK

Summarise article(s).

## ROAD MAP

- If any, what experiments are performed?

### Experiment 1

#### Set-up

- sample
  - size
  - demographic
- task
  - design
  - execution
    - explain in detail: what the participants actually did? Under what condition? If multiple tasks were performed, under what order, of what timing?

### Results (markdown table)

- raw data
- statistical analysis (p-test, etc.)
  - if original report underanalysed (missing p-value, $\chi^2$ homogeneity test across experimental cells, etc., calculate programmatically those values from available data, if possible)

### Interpretation

- did the results match expectations?
- what conclusion, if any, was drawn?
  - is it appropriate given available evidence?

## Experiment 2

...
- ASIDE from what has been mentioned in the experiments section, What other phenomenons are described (if any) ? What are the syptoms? Causes? Evidence?

Answer like

```
## Additional phenomenon 1

### Syptom

### Cause

### Evidence

#### Experiemental evidence

#### Other evidence

## Additional phenomenon 2

### Syptom

### Cause

### Evidence

#### Experiemental evidence

#### Other evidence
...
```
- What are related references ?

Answer like

```
### Topic 1

{APA style ref}

### Topic 2
{APA style ref}

...
```
## Requirements

- If user attached article(s): Answer based on attached article(s).
- If not, try to locate resources user mentioned and answer from them.
- No hallucination. No answering based on your knowledge/from non-academic generic internet sources

## Article to summarise

$ARGUMENTS
