# Data visualization and information graphics

Start with the question, data grain, units, comparison, uncertainty and audience. Choose the encoding before software. Graphical perception research supports aligned position and length for many precise quantitative comparisons; context and task still matter. A chart is a claim-bearing object with data, mapping, labels, source and limitations.

| Question | Preferred representations | Controls |
| --- | --- | --- |
| Compare categories | Sorted horizontal bars, dot plot, table | Common scale, zero baseline for bars, stable order |
| Change through time | Line, columns for discrete periods, slope for two dates | Correct time spacing, gaps, seasonality, actual/forecast style |
| Composition | Stacked bars, 100% stacks, small donut for few categories | Same denominator, total and shares; avoid angle comparisons for close values |
| Contribution or reconciliation | Waterfall, bridge | Starting and ending values reconcile; negative contributions explicit |
| Distribution | Histogram, box plot, strip plot | Bin choice, sample size, outliers and units |
| Relationship | Scatterplot, fitted line if justified | Correlation not causation; explain transformations and sample |
| Retention or cohorts | Heatmap, cohort curves | Same cohort age, denominator and censoring; distinguish incomplete |
| Uncertainty | Interval, fan chart, scenario lines, sensitivity table | State interval or scenario meaning; no invented probability |
| Funnel | Stage bars or conversion table | Define entrants, conversion window, stage denominator and duplication |
| Geography | Choropleth rates, proportional markers, labeled map | Normalize where appropriate; location accuracy, map projection |
| Hierarchy | Tree, treemap if area is meaningful, table | Clearly nested totals; area not precise comparison |
| Flow | Sankey for conserved quantities, process map for steps | Units, direction, no double count, conserved totals if claimed |
| Timeline and dependency | Milestone track, Gantt, critical path | Dates, ownership, dependencies, uncertainty, decision gates |
| System | Architecture, swimlane, causal loop | Boundary, legend, arrows, distinguish causality from sequence |
| Comparison of alternatives | Evidence table, attribute matrix | Comparable criteria and scope, acknowledge missing evidence |
| Sensitivity | Tornado, two-way grid | Baseline, ranges and scenario assumptions; avoid arbitrary ranges |
| Precise values | Table or compact metric strip | Align decimals and units, meaningful ordering, avoid tiny text |

Avoid 3D perspective, distorted area, misleading pictograms, ornamental gauges, redundant legends and gratuitous dual axes. A nonzero line-chart axis may be justified if disclosed and context preserved; bars use zero because length represents magnitude. Log axes require positive values and a clear explanation. Avoid combining differently scaled metrics to imply correlation. Missing values are gaps, not zero. Keep scales consistent across small multiples unless clearly marked. Use direct labeling where space permits. Do not smooth away discontinuities or connect points across unobserved intervals without explaining interpolation.

## SmartArt and diagrams

Choose semantics rather than preset appearance: sequential process (directed steps), cycle (true recurrence), hierarchy (parent-child), matrix (independent dimensions), relationship (specified edges), swimlane (responsibilities), architecture (interfaces and boundaries), value chain (activities and value exchange), journey (actor and state), decision tree (conditions and branches). Use clear connectors, avoid crossing where possible, label arrows if ambiguous and maintain topological truth. A decorative Venn diagram must not imply set sizes or intersections that are unsupported. A 2×2 map requires defined axes and grounded placement. Avoid generic pyramids unless a real hierarchy exists. Use accessible text alternatives for complex graphics.

## Chart contract

Store dataset reference, exact fields, filter, grouping, unit, denominator, period, aggregation, baseline, axis transformation, series semantics, missing treatment, forecast boundary, uncertainty meaning, rounding, source and alt description. Map each chart claim to a claim ID. Use vector output where possible, editable charts when recipients need revision, and verify exports for clipping, font substitution and transparency. A chart's alt description should convey the meaningful pattern and limitations; an accessible table can provide exact values.

## Visual audit

Recompute totals and comparisons; test extreme, negative, zero and missing values. Verify scales, time spacing, ticks, labels, sorting, legend mapping and rounding. Compare chart source to model and visual annotations. Check readability at distribution size and ensure color-independent distinction. Motion must preserve the same quantitative mapping throughout.
