# Seven-day behavioral pilot

**Riskiest assumption.** People with outfit-selection friction will actually wear combinations REWEAR recommends. The interviews informed that hypothesis and functional QA verified the software. This experiment is proposed.

## Protocol

1. Recruit three people who can describe a recent occasion when choosing from their existing clothes took more effort than they wanted. Explain what data will be collected and obtain consent.
2. On day one, help each participant digitize a starter wardrobe suitable for the coming week. Record where setup succeeds or stalls. Start the seven-day window at enrollment.
3. Ask participants to generate recommendations for real occasions, and to record a wear after actually leaving the house or dressing for the intended occasion. Use the app's wear tracking plus a brief wear log to connect the original recommendation, garment IDs and actual wear date.
4. On day seven, check confirmations and ask about combinations skipped, pieces swapped, occasions missed, setup friction and recommendation relevance. Reconcile uncertain records with participants. Keep participation and garment details private.

## Weekly Outfits Worn per User

Divide the confirmed distinct participant–outfit pairs worn within seven days by the number of enrolled participants. Count each combination of stored garment IDs once per participant, regardless of order, repeated wear or duplicate saved versions. The same combination can count once for each distinct participant who wore it. A materially edited outfit is evidence for a separate qualitative observation unless that combination also appeared as an eligible AI recommendation. Count an app entry or day-seven self-report that confirms the occasion and combination. Saves, generations, missing confirmations and post-window wears add zero to the numerator. Everyone enrolled remains in the denominator, including participants who never finish onboarding.

**Proposed threshold:** at least **2.0 per enrolled participant on average**. Three enrollments require **six confirmed user–outfit pairs**. Also inspect the individual counts since one participant can contribute disproportionately. This is an exploratory decision threshold from the final pitch, updated from an earlier participation-based target. The preparation guide describes it as a cohort-normalized version of the team’s Weekly Outfits Worn metric. Three participants can surface problems and inform another iteration, with limited evidence about adoption at scale.

## Candidate diagnostics for later

| Signal | Proposed operational definition |
| --- | --- |
| Wardrobe Completion Rate | Share of enrolled users who save the agreed starter wardrobe. |
| Scan Success Rate | Successful, editable garment reviews divided by photo-processing attempts. |
| Recommendation Acceptance Rate | Recommendations explicitly saved or accepted divided by recommendations shown. |
| Day 7 Retention | Share of enrolled users who use a meaningful wardrobe or styling action on day seven. |
| Weekly Outfits Worn | Participant-level count of distinct recommended combinations confirmed worn. |
| Recommendation generation time | Elapsed time from submitting a request to a usable suggestion, tracked by mode and alongside failures. |

These are candidate definitions for investigation. Registrations, saves and generation counts can explain funnel behavior, while confirmed wears address whether users put recommendations into practice.
