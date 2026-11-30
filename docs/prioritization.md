# Prioritizing the validation scope with RICE

The final pitch scored seven capabilities over a four-week scenario with 20 potential users. Reach is the estimated number of people touching a capability in that period. Impact is the team's relative estimate from 1 (low) through 3 (high). Confidence discounts the estimate for evidence gaps. Effort is estimated person-days. These are subjective planning inputs. The archive supports the ranking as final validation prioritization, with no dated evidence that it governed the original implementation order.

**RICE = Reach × Impact × Confidence ÷ Effort**

| Capability | Reach | Impact | Confidence | Effort | RICE |
| --- | ---: | ---: | ---: | ---: | ---: |
| AI-assisted wardrobe digitization | 20 | 3 | 80% | 3 | 16.00 |
| Personalized AI Stylist | 18 | 3 | 80% | 3 | 14.40 |
| Manual outfit creation | 14 | 1 | 80% | 2 | 5.60 |
| Smart Shopping Assistant | 12 | 2 | 50% | 3 | 4.00 |
| Purchase compatibility | 10 | 2 | 50% | 3 | 3.33 |
| Saved outfits and wear tracking | 12 | 1 | 50% | 2 | 3.00 |
| Automated weekly outfit planning | 10 | 2 | 50% | 5 | 2.00 |

[Download the CSV](../prioritization/rice-analysis.csv)

## Reading the inputs

The confidence rationale comes from the final pitch. Where the source gives no input-specific notes for reach, impact or effort, the explanations below are interpretations of the capability and ranking.

| Capability | Reach and impact rationale | Confidence and effort rationale |
| --- | --- | --- |
| Wardrobe digitization | Expected to touch the whole cohort because wardrobe data fuels recommendations. High leverage as a workflow prerequisite. | The flow works technically. Photo processing, metadata review and persistence account for the middle effort estimate. |
| Stylist | Most of the cohort could benefit once a wardrobe is ready. Outfit matching directly addresses the discovery signal. | Interviews surfaced matching friction. Context, structured generation and outfit validation contribute to effort. |
| Manual outfits | A meaningful subset may want control. The convenience gain is lower because people already combine clothes independently. | Existing behavior supports the use case. Editing and saving can reuse garment and outfit data. |
| Shopping Assistant | Relevant to a subset with purchase intent. Contextual advice could have moderate impact on those decisions. | Shopping behavior and demand for automated advice need further research. Context, dialogue and useful recommendations are added work. |
| Purchase compatibility | A narrower need triggered by a specific item. It can influence a concrete purchase. | Limited behavioral evidence. A hypothetical photo and owned pairings add processing and integration effort. |
| Saved outfits and wear tracking | Some users may keep successful looks. This is a supporting convenience and a way to record behavior. | Repeated logging is uncertain. It builds on existing outfit persistence. |
| Weekly planning | A subset might plan multiple days. Scheduling could provide moderate convenience after core recommendations work. | It is still hypothetical. Scheduling and multi-day constraints introduce the largest estimated effort. |

The 80% values are optimistic for a small qualitative sample and an unrun behavioral pilot. They are evidence judgments with no statistical interpretation. The first six capabilities exist in the prototype. Pairing the first two isolates the quickest path to testing the wearing hypothesis.
