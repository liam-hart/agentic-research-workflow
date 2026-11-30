# Data display, uncertainty, and statistical reporting

Use this reference when a figure shows distributions, group comparisons, paired or repeated measures, error bars, or time courses, and when writing the statistical part of a legend. Every rule here was checked against the source text (see [sources.md](sources.md)). The papers do not give numeric cutoffs for "small n", so this skill does not either. The estimand, the model, and the approved uncertainty display still come from `statistics`.

## Show the data

- A bar or line graph of a continuous measure is a visual table. Bars are designed for categorical variables, and they hide the distribution, the sample size, and outliers (Weissgerber 2015; Rousselet 2016; Fujii 2026).
- For small groups show every observation. For larger samples show the distribution and the summary together. A box plot or histogram of a few points is hard to read (Weissgerber 2015).
- A raincloud plot (half-violin density, jittered raw points, summary) is one way to do it. Its density layer shows distribution shape and is not a basis for inference, and the summary layer is flexible, not fixed (Allen 2021).
- For a point estimate such as a ratio, points with confidence intervals read more accurately than bars (Fujii 2026).
- Convey the study design in the figure: which points belong to the same participant (Weissgerber 2015).

## Paired and repeated measures

- Link each participant's observations with a line, or plot the within-participant difference. Lines show that the same measurement was repeated (Weissgerber 2019; Rousselet 2016).
- For longitudinal data show individual trajectories next to the summary line. Small multiples and selected individuals are alternatives (Weissgerber 2019).
- For paired nonparametric data show the median of the differences, not the per-condition medians (Weissgerber 2015, Box 1).
- Independent-group error bars say nothing about a within-group comparison. Show the confidence interval of the differences instead (Cumming 2007, rule 8).
- Time courses (ERP, pupil, gaze proportion): a mean-only curve is a bar graph without error bars. Show the variability, plot the difference time course because readers cannot subtract two curves by eye, and report how many participants show the effect in the group's direction (Rousselet 2016; Pernet 2020).

## Error bars and uncertainty

- Say what the bars are (SD, SE, or CI) and the sample size `n`. `n` counts independent replicates. Technical replicates of one participant or one session do not add to it, and a single representative run has `n = 1` and no error bars or p-values (Cumming 2007, rules 1–3).
- Rules of thumb for independent groups, not tests. They are conditional on `n`, so state them only with it:
  - SE bars, `n = 3`: doubled SE bars that do not overlap indicate p < .05.
  - SE bars, `n ≥ 10`: a gap of one SE indicates p ≈ .05 and a gap of two SE indicates p ≈ .01.
  - 95% CI bars, `n ≥ 10`: overlap of half an arm indicates p ≈ .05, and tips just touching indicate p ≈ .01. At `n = 3`, overlap of one full arm indicates p ≈ .05.
- Readers treat an interval as the range of the data, or as a deterministic cutoff, even with a key beside it (Padilla, Kay and Hullman; Franconeri 2021). Overlapping 95% CIs are commonly misread as "not significant". When an interval is needed for a non-specialist audience, add a more representative display (scatter, violin, quantile dotplot).
- A quantile dotplot (each dot a fixed share of the probability, such as 5%) supports risk decisions better than intervals or densities. It suits talks and lay audiences. A manuscript for specialists usually keeps the defined CI.
- Never draw a significance bracket without naming the exact comparison and the multiplicity convention (already a rule in `SKILL.md`). The sources reviewed give no bracket convention of their own.

## Statistical content of a legend

- Name the test or model, the factors (within or between participants), interaction terms, the post-hoc procedure and the multiplicity correction, the test statistic with degrees of freedom, and the exact p. Report effect sizes with confidence intervals, and say whether variances were assumed equal (Weissgerber 2018). The reporting audit it describes found about 95% of ANOVA papers could not be identified from their text.
- Neuroimaging and electrophysiology: show variability measures, label every displayed scale, and describe the thresholding method on a thresholded map. Raw or unthresholded maps for all channels, times, and frequencies go in the supplement or an archive (Pernet 2020; Nichols 2017). Report the test statistic and effect size, report expected effects whether or not significant, and give chance level for decoding (Pernet 2020).
- Share the scripts that generate every figure (Nichols 2017; Peng 2011 urges publishing code with the data).

## Eye-tracking displays

- Observers revisit header rows and legends most (Bylinskii 2017). That is a revisit count per area of interest, not a legend-to-mark saccade finding. Keep legends short or replace them with direct labels.
- The taxonomy of gaze visualisations (Blascheck 2017) and the reporting guide (Carter and Luke 2020) were not readable for this pass. Read them before adding rules about heatmaps versus scanpaths or about calibration display.
