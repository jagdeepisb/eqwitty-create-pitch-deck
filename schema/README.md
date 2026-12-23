# Business and slide data contract

The JSON schema defines the structural record for creation and delivery. It uses JSON Schema Draft 2020-12, not a financial validator. The contract incorporates a [model-specific record](model-record.schema.json) with 28 named economic models and an explicit `other` route. Each field is required structurally and may be marked unknown, disputed or not applicable with a reason. Available observations must link to at least one claim or metric. The common record links the module to its revenue engine using `engine_id`. Use both schemas in the same directory; configure the validator to resolve the relative reference locally. Extend the contract through versioned, explicit model-specific schemas rather than silently adding free-form keys. No real company data or examples are included.

## Semantic invariants (require additional validation)

- IDs must be unique across each collection; every referenced ID resolves.
- Every non-unknown factual claim must have traceable source evidence or be labeled as management-reported, forecast or assumption as appropriate; unsupported decisive claims block release.
- Unknown is not zero; a missing metric value has a reason, never a fabricated placeholder.
- Metrics require period, scope, unit, definition, method and evidence or assumption references. Values and currencies cannot be silently mixed.
- Slide order is unique and contiguous within each variant; every visible quantitative proposition resolves to a metric or explicit calculation.
- Require exactly one model record per material revenue engine; engine IDs and model names must match the business record. For the `other` route, obtain specialist review and document the rationale. Activate all material revenue-engine modules and stage/sector overlays. Every decision-critical question has a slide, controlled exhibit, acknowledged gap or justified exclusion.
- Actual and forecast periods, sources, funds and cash must reconcile to the underlying model. JSON Schema alone cannot enforce cross-record arithmetic or truth.
- A release review must include recorded visual inspection of actual exported artifacts. No schema pass implies release approval.

See [business routing](../handbook/04-business-models.md), [financial integrity](../handbook/05-finance.md), and [review standard](../handbook/10-review.md). Schema changes require compatibility review, positive and negative fixtures and semantic checks before an automated validator is claimed.

