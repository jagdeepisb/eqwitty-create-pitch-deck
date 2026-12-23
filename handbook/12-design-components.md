# Design components and micro-level production rules

This catalog specifies what to design and how to test it. It does not prescribe a universal visual theme. Every deck chooses its own coherent design tokens and uses only components that support its argument.

| Component | Anatomy | Acceptance test |
| --- | --- | --- |
| Title block | Section context if necessary, message headline, optional qualifier | Stable vertical anchor; no orphan words; message fits without shrinking |
| Metric spotlight | Value, definition, period, unit, comparator if relevant, source | Reader can identify exactly what was counted |
| Metric strip | Related metrics in a deliberate order, shared baseline and units | No unrelated KPIs; alignment makes comparison easier |
| Evidence caption | Chart meaning, period, caveat or basis | Does not duplicate headline; important caveat visible |
| Source note | Human-readable source and exact exhibit reference or link | Legible at intended reading size; direct link resolves |
| Text column | Short paragraphs or structured bullets with parallel grammar | Reading line length and leading support scanning |
| Comparison table | Criteria, alternatives, comparable values, unknown notation | Columns align; no color-only meaning; unmeasured is not false |
| Financial table | Periods, currency, line items, subtotal hierarchy, actual/forecast boundary | Decimal alignment; signs, totals and rounding correct |
| Product screenshot | Authentic state, crop, annotations, visible scale, caption | Text readable where necessary; no sensitive data |
| Image panel | Licensed asset, focal point, crop, contrast and provenance | No implied factual proof from decorative imagery |
| Diagram | Node role, connector role, direction, boundaries, legend if needed | Reader can reconstruct relationship from labels |
| Timeline | Time scale or explicitly categorical stages, milestones, dependencies | Dates not spatially misleading; uncertainty visible |
| Quote | Attributed speaker role, date/context, permission | No edited meaning or representative claim without support |
| Section transition | Relevant transition proposition or short section title | Does not slow the deck unnecessarily |
| Footer | Page number, confidentiality if required, source location | Consistent zone, no overlap with content |
| Navigation | Progress, controls, target or appendix index | Keyboard reachable, visible focus, functional on return |
| Logo and marks | Approved variant, clearspace, size, contrast | No stretched marks, implied endorsement or raster blur |

## Typography and optical craft

Create a hierarchy by font size, weight, width, leading, color and placement rather than by size alone. Define body line-height proportional to typeface metrics and test the actual font. Avoid justified narrow columns and accidental rivers. Apply nonbreaking spaces to units where needed; prevent currency symbol separation and avoid ambiguous abbreviations. Keep heading line breaks syntactically meaningful. Use consistent decimal places within comparable metrics; do not add false precision. Use left alignment for most reading; right-align comparable numerical values. Chart label anchors should align with marks. Balance punctuation, baseline and optical edges. Check Unicode symbols, ligatures and fallback scripts in all export engines.

## Grid and composition mechanics

Specify safe area, column grid, gutter, title area, content zone, source area and baseline increments. Record layout in design coordinates, not screenshots alone. Use alignment lines as constraints; visual elements can intentionally break the grid for emphasis if their optical relationship remains deliberate. Limit layout variation to semantic archetypes. Use a flexible density mode rather than scaling every element down on a crowded slide. For tables, adjust column hierarchy and split when detail becomes illegible. Test the widest localized text and largest legitimate numeric values. Account for the visual weight of photographs, black fills, charts and text blocks.

## Image production and diagram geometry

Maintain an asset manifest with source, copyright/license, permissions, purpose, crop, file type, dimensions, alt description and permitted audience. Avoid upscaling poor images without disclosure where detail matters. Preserve product UI geometry; avoid decorative device frames that shrink useful content. Export vector icons consistently, use rounded or sharp caps intentionally, match corner radius and optical weight. For diagrams, use explicit connector ports, elbow routing and sufficient spacing; prevent connectors through labels. Use a legend only when mapping is not obvious. A static fallback must show every material relation shown in an animation.

## Design token specification

Choose and record canvas ratio, margins, grid, spacing scale, heading/body/caption families and weights, line heights, palette with semantic roles, chart series and forecast pattern, icon stroke, image treatments, corner radii, rules, footer, transition duration and easing, responsive reading mode and accessibility targets. Include allowed exceptions, rationale and test. Do not hard-code arbitrary hex colors or use proprietary fonts without rights. Use the same semantic tokens across presentation files, rather than relying on identical pixel coordinates when native and web rendering differ.

## Anti-patterns and repairs

A wall of uniform cards erases hierarchy: choose a single dominant evidence object. Huge meaningless numbers create false authority: define their economic significance. Decorative gradient or abstract art distracts from a technical claim: remove or replace with explanatory content. Floating labels create ambiguous ownership: anchor to marks. Inconsistent icons and imagery signal uncontrolled production: normalize family or remove. Dense slides with tiny type: move optional details to appendix, preserve essential caveats, or split. Repeated bland headlines: write the precise claim. A visually beautiful claim without evidence: block release.
