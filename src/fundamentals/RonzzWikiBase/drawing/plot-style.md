## PLOT STYLE — ronzz.ORG scientific figures

Reference figures (follow them):

- [[File:Social-Loafing-Expectancy-Value-95CI.svg]] — grouped dot-and-whisker, two series, `n` labels.
- [[File:Teger-Pruitt-1967-Group-Risk-Shift-Mean-95CI.svg]] — bars with 95 % CI, zero line, `p` values.

### Canvas, type, colour

- White background; no frame, shadow, gradient, 3-D effect, or chartjunk.
- Serif only: `Liberation Serif`, `Times New Roman`, Times.
- Ink `#1a1a1a`; secondary `#4a4a4a`; grid `#dcdcdc`; zero/reference line `#333333`.
- Series palette in order: `#1f4e79` navy, `#b45309` amber, `#c55a11` orange, `#2e7d6f` teal, `#909090` grey. Pair colour with a marker or hatch so the figure survives greyscale.
- **The `house` theme is this style, in code.** It serves the chart category, so `load_theme(name="house")` is what applies the palette, the grid, the hairline axes and the type scale. Do not set these by hand.
- Type sizes: title 12.5, axis labels 11, tick labels 10, annotations 9. At most three sizes per figure.

### Axes and grid

- Left and bottom spines only; ticks outward.
- Horizontal major grid only, `#dcdcdc`. No vertical grid; a vertical guide may separate groups.
- Axis labels carry units. Use the typographic minus `−` (U+2212). A shared multiplier belongs in the axis label (`· 10⁻⁹`), with `axes.tick_format.factor` dividing the tick numbers — never `1e-9`.
- Draw a zero/reference line `#333333` when values can be negative.

### Statistical marks

- Means: a filled circle marker, or a bar from zero.
- 95 % CI: the series' `errors` (symmetric half-widths) — a capped whisker on a point or a bar end. A line's interval is a `bands` ribbon.
- Dot-and-whisker for means; bars for magnitudes; line + ribbon for continuous series.
- Error bars are 95 % CI unless the caption says otherwise. Compute with `scipy.stats.t.ppf(0.975, df)`; `df = n − 1` for one sample, Welch–Satterthwaite for two samples.
- Bars start at zero; never truncate a bar axis. Do not connect categorical means with a line unless the categories are ordered.
- No error bar on a single observation; write `n = 1`.

### Title, notes, key observation, provenance

{{include:RonzzWikiBase/drawing/plot-text}}
- **A user instruction overrides this section.** If the user says the caption lives on the wiki page, omit the in-figure title and footer; do not debate it.
- Add `<title>` and `role="img"`/`aria-label` with the title and a one-sentence description.

### Size and output

- Single panel 720×375 or 800×584; grouped 800×584. The chart measures its own margins from the tick labels, so pin the BOX, not the margins.
- Export the SVG to `/exports/<kebab-case>.svg` and `validate_svg` it. Upload only the SVG unless the user asks for another format.
