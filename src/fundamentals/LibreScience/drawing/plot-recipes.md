## RECIPES — svg-mcp charts

Every recipe is a `{{tool:svg-mcp:add_chart}}` call (or `{{tool:svg-mcp:add_chart_from_ir}}` for a port) inside the
`house` document opened in PLOT TOOLS. `execute_code` is for the statistics only; the numbers it
computes go into the tool call.

### Statistics (execute_code)

```python
import math
from scipy import stats
import numpy as np

def ci95(values):
    values = np.asarray(values, dtype=float)
    n = values.size
    se = values.std(ddof=1) / math.sqrt(n)
    half = stats.t.ppf(0.975, n - 1) * se
    return float(values.mean()), float(half), n
```

Print the means, the half-widths and `n`; never carry a CI into the figure without them.

### Means with 95 % CI — dot-and-whisker

```json
{{tool:svg-mcp:add_chart}} document_id=… kind="scatter"
data={"series": [
  {"name": "instrumental", "points": [[1, 2.31], [2, 2.02]],
   "errors": [0.44, 0.38]},
  {"name": "evaluative", "points": [[1, 1.74], [2, 2.11]],
   "errors": [0.39, 0.42]}]}
axes={"x_ticks": [1, 2], "y_min": 0}
```

`errors` are the CI half-widths. Keep one marker per series and pair colour with shape
(`"marker": "triangle"` on the second series) so it survives greyscale.

### Bars with 95 % CI

```json
{{tool:svg-mcp:add_chart}} document_id=… kind="bar"
data={"categories": ["low", "high"],
      "series": [{"name": "detection", "values": [0.41, 0.63], "errors": [0.07, 0.06]}]}
```

Bars start at zero; do not pin a non-zero `y_min` on a bar chart.

### Line with a 95 % CI ribbon

Two extra series carry the interval edges and a `band` joins them:

```json
{{tool:svg-mcp:add_chart}} document_id=… kind="line"
data={"series": [
    {"name": "mean", "points": [[1, 3.1], [2, 3.4], [3, 3.2]]},
    {"name": "lower", "points": [[1, 2.6], [2, 2.9], [3, 2.7]]},
    {"name": "upper", "points": [[1, 3.6], [2, 3.9], [3, 3.7]]}],
  "bands": [{"between": ["lower", "upper"], "label": "95 % CI"}]}
```

The two edge series share the mean's x sequence; the band is drawn behind the line.

### A chart ported from an image or a PDF

1. `{{tool:pdf-figures:digitize_chart}}(filepath=<the attachment or PDF path>)`.
2. Read `report.unresolved` and look at the overlay. Ask the user **one** compact question for
   the axis titles/units, the series names and any label the OCR missed.
3. Re-run with `hints` if a stage was wrong:

```json
{"x": {"label": "Atomic volume (cm³·mol⁻¹)", "scale": "log", "ticks": [1, 10, 100]},
 "y": {"label": "Young's modulus (GPa)", "scale": "log", "ticks": [1, 10, 100, 1000],
       "factor": 1000000000},
 "series": ["Elements"],
 "labels": [["Li", "Na", "K"]],
 "legend": ["Elements", "Best fit line"]}
```

`x.ticks`/`y.ticks` are in increasing value order. `factor` divides the tick labels (the axis
label carries `· 10⁻⁹`).
4. `{{tool:svg-mcp:add_chart_from_ir}}(document_id=…, ir=<the returned ir>)`.
5. Correct with `{{tool:svg-mcp:edit_chart}}` (title, a data point) and `{{tool:svg-mcp:add_labels}}` (the source note, `n`).

Never redraw a port by eye crop by crop: the extractor returns the data, and the overlay is the
one picture to review.

### Log axes and a shared multiplier

```json
axes={"x_scale": "log", "scale": "log",
      "tick_format": {"factor": 1000000000, "decimals": 1}}
```

`x_scale` is the numeric x (line/scatter). The factor changes only the LABEL text; the values
stay in data units, and the axis label states the divisor.

### Notes, `n`, `p`, key observation

`{{tool:svg-mcp:add_labels}}` with `items=[{text, x, y, role:"caption"}]` — it measures and
de-collides. Keep `n` under a category, `p` under the label only when computed, and the key
observation one sentence. Footer text (source, Libre Science URL) is a label at the bottom of
the canvas, per PLOT STYLE.

### Credit, audit, export

`{{tool:svg-mcp:add_attribution}}` (own work / completely redrawn port / derivative port) → `{{tool:svg-mcp:audit_document}}`
until `ok` → `{{tool:svg-mcp:export_svg}}("<export root>/<kebab-case>.svg")` → `{{tool:svg-mcp:validate_svg}}` → upload.
