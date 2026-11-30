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

![Horizontal chart of the seven RICE scores, from wardrobe digitization at 16.00 to weekly planning at 2.00](../assets/rice-ranking.png)

[Download the CSV](../prioritization/rice-analysis.csv)

## Reading the inputs and scope decisions

The confidence rationale comes from the final pitch. Where the source gives no input-specific notes for reach, impact or effort, the explanations below are interpretations of the capability and ranking.

| Capability | User problem and reach / impact rationale | Confidence and effort rationale | Status, priority and dependencies |
| --- | --- | --- | --- |
| Wardrobe digitization | Users need visibility into what they own. It serves the full planning cohort and unlocks the main workflow. | Technical feasibility supports 80%. Photo processing, review and persistence account for the effort. | Implemented. First pilot priority. Depends on photo review and editable attributes. |
| AI Stylist | Matching a complete look is a direct response to the occasion-specific friction. Most users with a starter wardrobe could benefit. | Discovery supports the problem. Context, structured generation and validation require integration. | Implemented. Second pilot priority. Depends on digitized garments and eligibility rules. |
| Manual outfits | A subset wants more control when a suggestion misses. The gain is smaller because users already combine clothes independently. | Existing behavior supports the use case. Editing reuses garment and outfit data. | Implemented support. Depends on the wardrobe and outfit persistence. |
| Shopping Assistant | People with purchase intent may value advice about what works with owned pieces. | The value of automated advice remains uncertain. Bounded dialogue, constraints and combinations add effort. | Implemented support. Depends on an existing wardrobe. Improve follow-up quality before making it a pilot focus. |
| Purchase compatibility | A prospective buyer needs help with one specific garment. | Behavioral evidence is limited. It requires an item photo, reviewed attributes and a pairing workflow. | Implemented support. Depends on wardrobe context and the photo pipeline. |
| Saved outfits and wear tracking | Reusing a good look and logging whether it was worn helps users and the experiment. | Repeated logging is uncertain. The workflow reuses outfit persistence. | Implemented support and necessary for measurement. Depends on a saved outfit or an experiment log linked to the recommendation. |
| Weekly planning | A subset may have a recurring planning need after the single-outfit workflow proves useful. | This remains hypothetical. Scheduling and multi-day constraints drive the largest effort estimate. | Deferred. Requires evidence of repeated wear and a specific planning problem. |

The 80% values are optimistic for a small qualitative sample and an unrun behavioral pilot. They are evidence judgments with no statistical interpretation. The first six capabilities exist in the prototype. Pairing the first two isolates the quickest path to testing the wearing hypothesis.
