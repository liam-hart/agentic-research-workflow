# Clarity, text, and colour

Use this reference when choosing a chart, simplifying a crowded figure, or picking colours for data that are not categorical gaze kinds. Source: Jambor 2025, Nature Cell Biology 27:879–883 (a Comment, not a standard), adapted here. A venue convention or an approved analysis overrides any item here, and a deliberate omission is fine when the figure already follows a field convention.

## Chart choice

- Choose the chart that represents the data type accurately and that the audience already reads. Common-scale encodings (position on a shared axis: scatter, dot, bar, line) are read more accurately than angle or area encodings (pie, bubble).
- Do not show a distribution as a bar with an error bar. Show the observations, or a distribution summary plus the observations, so variability stays visible. This complements the paired-data and "preserve all valid observations" rules in `SKILL.md`.
- Use a specialised chart (boxplot, Kaplan–Meier, raincloud) only when the audience can read it or the legend says how to.
- Ask whether a table is better. Tables suit detailed values, baseline characteristics, and model estimates. Figures suit distributions, correlations, time trends, and complex comparisons (Fujii 2026).
- The mark carries a message beyond the values. A bar implies discrete categories and a line implies a continuous variable, so do not draw a line across unordered categories. Connecting scatter points implies one entity. Bars placed together set which comparison readers make first (Fygenson 2025, a framework paper whose claims are cited from other studies and untested here). Check what a design implies before checking how quickly it reads.
- State the message before choosing the design. A figure that only reproduces a statistical output is a weak figure (Fujii 2026).
- Scale complexity to the reader's time: a talk figure carries one message with directly annotated key values, and an article figure can carry more detail if its structure stays clear (Fujii 2026, an unevidenced practitioner framing).
- A distribution, paired, or time-course display follows [data-display-and-uncertainty.md](data-display-and-uncertainty.md).

## Simplify

- A complex message gets annotation, label, and layout work first, then less data per chart.
- Use small multiples (identical charts on a shared axis layout, one grouping factor each) before inventing a new encoding. Facet in code (`facet_wrap`) so the scales stay shared.
- For a talk, build a dense result in successive charts that each highlight one subset, with the rest muted. A page figure usually cannot afford the space, so it stays one chart or small multiples.
- Descriptive titles and direct labels or arrows carry the key point better than a neutral title plus a legend.

## Text

- Say each thing once. Units belong on the axis, not repeated in the title, tick labels, and legend.
- Keep text horizontal. For long category labels, flip the axes instead of rotating (line charts are the exception).
- Do not mix fonts or styles for emphasis. Italics already encode meaning (genes in biology, statistical symbols in APA), so reserve them for that.
- Test each abbreviation on someone outside the subfield, and spell out any that is ambiguous even when the legend defines it.
- Titles sit top left. A data source or attribution goes at the bottom.
- Prefer direct labels to a legend wherever the geometry allows. Where a legend is unavoidable, keep it short and out of the data. Integrate relevant text into the figure as annotation and use highlighting to narrow attention to the single most important comparison (Franconeri 2021).
- Write an informative title when the venue allows a title inside the figure. In an eye-tracking study of 393 visualisations, titles were fixated 59% of the time (76% at the top versus 63% at the bottom), and descriptions of the figure were better with a title than without (Borkin 2016). Titles also steer the first takeaway (Fygenson 2025), so check that the title says what the figure supports.

## Focus

- Mute what is not the message: grey for non-critical elements, thinner lines, smaller points, transparency for overplotted points.
- Remove boxes, bold axes, background fills, and excess ticks. Keep gridlines thin and few. A log axis or other unusual layout may need them.
- A background colour is allowed only with strong contrast against every mark on it.
- Align tick marks, labels, titles, and panel labels across panels. Fill empty space in a multi-panel layout and keep it symmetric, for example by resizing individual panels, so no gap looks accidental.

## Colour by data type

Your figure kit's categorical palette covers categorical marks (see [style-kit.md](style-kit.md)). Use these rules for everything else:

| Data | Scale | Rule |
|---|---|---|
| Categorical, no order | Distinct hues or patterns | More than about four hues is rarely colour-blind-safe. Past four, add shape, line style, or direct labels |
| Ordered groups, sequential values | One hue, light to dark | A multi-hue scale is acceptable only if it is perceptually uniform (viridis, cividis). Never rainbow or jet |
| Above or below a reference | Two contrasting hues with a neutral centre (white or grey) | Centre on the reference value, such as zero or the median, and say so |

- Rainbow maps should not be used. A sequential map needs an even, monotonic lightness gradient. Use the widest lightness range the data allow, and do not stretch or squeeze a colour map or place heatmap tiles in contact (Crameri 2020; Nuñez 2018, which derives cividis by optimising viridis for colour-vision deficiency).
- Keep the colour scale type matched to the data type, and keep the number of colours and groups small (Fujii 2026).
- The mapping must fit the referent. Navy for high sea-ice concentration reads as open water, and darkness is often read as "more" (Fygenson 2025). Say what dark and light mean in the legend and check it against the physical quantity, such as gaze density or dwell.
- Check colour early in the analysis, not only before submission (Crameri 2020).
- Show every colour scale with a legend or colour bar, with units.
- Check contrast against the background, especially for small marks (thin lines and points are less forgiving than filled areas).
- Check the result in greyscale and under colour-vision deficiency simulation, as in [rendered-qa.md](rendered-qa.md).
- Keep one colour scheme across all figures in a paper or talk.
- Colour carries a key distinction only when something else (label, symbol, position) carries it too.
