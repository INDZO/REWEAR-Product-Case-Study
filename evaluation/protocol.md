# Evaluation protocol

The unit is one scenario in one mode. Run all 39 synthetic cases through the local baseline and the 14 marked paired through each live model. Negative and recovery paths can run with no provider credentials. For classification the offline expectation is an editable manual path and has no accuracy score. Record measured request wall time separately from image preparation or history setup.

Freeze these acceptance gates before execution:

| Scope | Gate |
| --- | --- |
| Live usability | At least 90% of paired positive requests return the intended response class, regardless of whether every quality check passes. |
| Styling and shopping constraints | At least 90% of applicable usable recommendation responses meet all explicit hard constraints. |
| Wardrobe grounding | Every scored usable recommendation response references only fixtures in the active wardrobe. Empty outputs cannot earn grounding credit for positive scenarios. |
| Image classification | At least 80% across the four pre-labeled fields on scorable returned classifications. Report exact all-field accuracy separately. |
| Manual recovery and input validation | Every prescribed safe rejection and all four explicit recovery actions pass. |
| Interaction latency | Live nearest-rank P95 at most 15 seconds over paired attempts, including failures. |
| Spend | $0 incremental provider charges. Use a dedicated billing-disabled project and existing app-side request caps. |

Rules for quality include outfit completeness and distinctness, owned IDs, requested metadata, hard exclusions, required items, and shopping currency/category/aggregate cap. The occasion tag is a contract check. The clothing checks for office, dressy footwear and winter layering are separate authored relevance proxies. Optional visual or semantic review is a single-reviewer judgment and is reported separately from automatic scores. See scenario JSON for exact expectations; do not edit thresholds based on results.
