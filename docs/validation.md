# Seven-day behavioral pilot

**Hypothesis.** People who occasionally struggle to choose an outfit will wear suggestions made from their own clothes. The discovery interviews identified moments of friction. The [synthetic AI evaluation](ai-evaluation.md) assesses whether the software can serve the workflow. The proposed pilot measures what people do with it.

## Protocol

1. Recruit three participants who can describe a recent real occasion when finding an outfit from their own wardrobe took more effort than they wanted. Obtain consent and agree on a small starter wardrobe relevant to the upcoming week. Start each seven-day window at enrollment.
2. On day one, help participants digitize the starter wardrobe. Record attempts, successful reviews, saved garments and repeated points of friction. Log when the first feasible recommendation is shown.
3. Ask participants to request outfits for real occasions. Capture the recommendation mode, generated combination, time shown, whether it was saved or edited, and any actual wear. Use the app's wear control and a short participant log keyed by pseudonymous participant ID, garment combination and date.
4. On day seven, reconcile app and follow-up reports. Ask what they wore, swapped or skipped and why. Review setup, relevance and confirmation friction. Keep raw logs and photos private and report aggregate results.

## Weekly Outfits Worn per User

Divide distinct confirmed **participant–outfit pairs worn within seven days** by **all enrolled participants**. Actual wear shows that the suggestion helped someone make a real decision. Record model and fallback mode so differences in completion do not disappear in the average.

- Count each distinct set of garment IDs once per participant, regardless of saved version, display order or repeated wear.
- Count a materially edited combination only if it was itself an eligible recommendation. Log other edits as qualitative feedback. Use the final pitch's AI-recommended scope for the primary threshold and report Local Rules wears as a separate diagnostic.
- Accept an app record or day-seven self-report that identifies the recommendation and confirms the wear date. Missing confirmation, post-window wears and dropouts contribute no pairs and remain in the denominator.

**Proposed threshold:** at least **2.0 per enrolled participant on average**. Three enrollments require six confirmed eligible pairs in total. The cohort-normalized measure comes from the final pitch. Inspect individual counts and missingness to understand uneven results.

## Supporting measures

| Measure | Definition and use |
| --- | --- |
| Wardrobe completion | Participants who save the agreed starter set ÷ enrolled. Diagnose setup friction. |
| Scan success | Photo-processing attempts that reach an editable review ÷ attempts. Distinguish cutout failure from a manual classification path. |
| Activation | Enrolled participants who see a feasible owned outfit ÷ enrolled. Capture time to first feasible outfit. |
| Recommendation acceptance | Distinct shown recommendations explicitly saved or accepted ÷ distinct recommendations shown. Track by mode. |
| Feature adoption | Enrolled participants who complete an action in each workflow ÷ enrolled. Use upload, recommendation, replacement or compatibility as distinct actions. |
| Day 7 retention | Enrolled participants with an intentional wardrobe or styling action on day seven ÷ enrolled. |
| Recommendation quality | Rate of suitable, unsuitable and unclear ratings among reviewed suggestions. Ask why an outfit was rejected or edited and retain the rating denominator. |
| Reliability and generation wait | Attempts that produce a usable result, error codes, and elapsed time to a usable result by mode. Log explicit recovery attempts and completions. |

## Decision rule

If the cohort reaches six confirmed pairs and the individual logs show meaningful use, plan a broader repeat with a more varied set of wardrobes. If the threshold is missed, find the earliest sustained drop-off. Simplify digitization for setup friction, refine constraints and garment selection for relevance misses, or reduce confirmation effort if people wore suggestions and struggled to record them. With three participants, treat the result as directional and preserve individual patterns in the analysis. Self-reported wear can have recall error, and the pilot cannot estimate changes in decision time or purchases without a separate design.
