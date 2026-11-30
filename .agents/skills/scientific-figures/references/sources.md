# Sources and verification

What each source contributes, how it was read, and what was left out. A rule in this skill that cites a source rests on text a reader checked, not on a search-engine summary.

## Provenance

- Selective adaptation of a public Nature-style figure skill.
- An LLM-assisted literature search proposed 30 papers. All DOIs resolved on CrossRef to the claimed authors and titles. Its summaries of what the papers say were then checked against the text, and many were wrong (below). Do not integrate a model-written summary without reading the source.

## Integrated

| Source | Read | Used for |
|---|---|---|
| Jambor 2025, *Nature Cell Biology* 27:879–883 (Comment) | Full text, local full-text copy; its Supplementary Material 1 checklist not read | [clarity-and-colour.md](clarity-and-colour.md), naive-reader check |
| Fujii 2026, "How to design effective scientific figures" (Comment) | Full body, local copy; no references | Table versus figure, message first, colour scale type, naive reader |
| Fygenson, Padilla and Bertini 2025 (framework paper) | Full body, local copy; figures image-only | What a mark or colour implies; describe-a-graph protocol. Untested framework |
| Weissgerber et al. 2015, *PLOS Biology* | Full text | Show the data; no bar graphs for continuous data; paired displays |
| Weissgerber et al. 2019, *Circulation* | Full text (author manuscript) | Paired and longitudinal displays |
| Rousselet, Foxe and Bolam 2016, *Eur J Neurosci* | Full text (accepted manuscript) | Distributions, linked observations, time-course differences |
| Allen et al. 2021, raincloud plots | Full text except references | Raincloud layers |
| Cumming, Fidler and Vaux 2007, *J Cell Biol* | Full text | Error-bar definitions and the rules of thumb |
| Padilla, Kay and Hullman, uncertainty visualisation | Prepress chapter, not the Wiley entry | Interval misreadings, dotplots |
| Franconeri et al. 2021, *Psychol Sci Public Interest* | Full text (author PDF) | Direct labels, error-bar misreading |
| Crameri, Shephard and Heron 2020, *Nat Commun* | Full text | Colour maps |
| Nuñez, Anderton and Renslow 2018, *PLOS ONE* | Full text | Linear lightness, cividis |
| Weissgerber et al. 2018, *eLife* | Full text except author response | Statistical content of a legend |
| Lundgard and Satyanarayan 2022, *IEEE TVCG* | Full text (arXiv PDF) | Four-level description of a figure |
| Borkin et al. 2016, *IEEE TVCG* | Full text | Titles and text draw fixations |
| Bylinskii et al. 2017 (book chapter) | Full text, author copy | Legend and header revisits |
| Pernet et al. 2020; Nichols et al. 2017 | Full text | Reporting items for EEG/MEG and MRI; sharing figure scripts |
| Nature editorial 2023; Thorp 2023, *Science* | Full text (Thorp via a third-party copy) | Generative-AI image policy |
| Peng 2011, *Science* | Full text | Publish code with data |

## Model-summary claims that did not survive checking

- Weissgerber 2015: "n < 15" appears nowhere. Violin plots are not mentioned. The sources give no sample-size cutoff.
- Cumming 2007: "non-overlapping SE bars do not show p < .05" is misstated. The paper gives specific, `n`-dependent gap and overlap rules (used above).
- Franconeri 2021: the paper describes the "bar as container" bias but does not tell authors to avoid solid fills. "20 dots" is implied by 5% per dot, not stated.
- Rougier 2014: no stated rule on shared axis limits or vector export.
- Crameri 2020: no explicit symmetric-lightness or neutral-centre rule for diverging maps.
- Weissgerber 2018: nothing on significance brackets.
- Wong "Layout": nothing on aligned baselines or panel-label placement.
- Borkin 2013: a one-second exposure in a memorability game, not a recall or hierarchy diagnostic. Borkin 2016 holds the eye-tracking evidence.
- Bylinskii 2017: no legend-to-mark saccade finding (saccades are future work).
- Nichols 2017: no figure guidance (no cluster-threshold labelling, no orientation labelling). Pernet 2020: no colour-map recommendation.
- Nature editorial: the exception for articles about AI was missed. Thorp 2023: no "editorial permission" route.

## Not integrated, and why

- Could not be read: Wong 2011 "Color blindness" and "Typography" (the 8–10 / 6–8 / 5 pt sizes are unverified), Kelleher and Wagener 2011, Liechti et al. 2017, Rolandi et al. 2011 (the grid and salience rules are unverified), Carter and Luke 2020, Blascheck et al. 2017 (the participant-count threshold is unverified).
- Journal and publisher figure specifications (column widths, fonts, panel-letter case, file formats, DPI) and publisher AI policies for Elsevier, COPE, Cell, PLOS, eLife, and APA. These change, and `SKILL.md` already requires reading the exact venue's current instructions. The APA manual's figure and note format applies only if a target venue uses it, so check it then.
- Torres et al. 2025 whitespace thresholds (20% and 60%): not read.
- Tufte 2001 and Cleveland and McGill 1984: foundational, not re-read here.
- Naegle 2021, "Ten simple rules for effective presentation slides": about slides, so it belongs with the `presentations` skill, not this one.
