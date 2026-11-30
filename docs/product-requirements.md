# Product requirements

Consolidated retrospective PRD based on the academy pitch, functional MVP and verification evidence. The requirements below describe what the product is designed to do, with pilot release criteria identified separately.

## Vision and value proposition

Help people make the most of clothes they already own. REWEAR gives people who occasionally get stuck an easy way to organize a starter wardrobe, style it for an upcoming occasion and decide whether a potential purchase expands their options.

**Audience.** Young adults with a usable wardrobe and a recent occasion where choosing an outfit took more effort than they wanted. A university day, work event or social outing gives them a concrete reason to try it. [Target user and job](../research/anonymized-research-synthesis.md#target-user-and-job)

## Primary user journey

```mermaid
flowchart LR
    Need["Occasion comes up"] --> Add["Build a starter wardrobe"]
    Add --> Review["Review and save a garment"]
    Review --> Ask["Request a look"]
    Ask --> Choose["Review, swap or save"]
    Choose --> Wear["Wear and confirm"]
    Add -. "Setup friction" .-> Review
    Ask -. "Explicit Local Rules retry" .-> Choose
```

The two early points to observe are finishing the starter wardrobe and finding the first outfit worth considering. The pilot follows both through confirmed wear.

## Scope and acceptance criteria

| Requirement | Acceptance criteria | Delivery scope |
| --- | --- | --- |
| Digitize clothing | Supported photos produce a reviewable cutout. The user can correct labels and explicitly save the garment. When optional classification is unavailable, attributes remain editable. | Core pilot path |
| Suggest an owned outfit | A feasible request produces a complete draft using eligible garments. Honor requested required items, exclusions and structured occasion, style and season fields. An infeasible wardrobe yields a clear empty state. | Core pilot path |
| Keep the user in control | The user can change an item or build and save their own look. Suggestions resolve to recognizable wardrobe pieces. | Implemented support |
| Close the loop after dressing | Users can save a suggestion and record that they wore it. The pilot log connects that confirmation to the recommendation and wear date. | Implemented logging plus pilot protocol |
| Support purchase decisions | Users can ask for bounded shopping advice, check a hypothetical garment against owned pieces or add an idea to a list. The app does not add hypotheses to the wardrobe as owned items. | Implemented support |
| Handle unavailable live AI | Explain provider failure and allow an explicit Local Rules retry for recommendations or manual review for classification. Preserve the original photo option if cutout processing fails. | Cross-cutting requirement |

The MVP supports one request at a time for an upcoming occasion. Automated weekly scheduling and virtual try-on are outside this scope. Physical camera capture and hosted scale are separate verification questions.

## Assumptions, risks and release criteria

| Risk or assumption | Evidence needed | Product response |
| --- | --- | --- |
| Digitizing clothes feels like too much work. | Compare attempts, successful reviews and saved starter garments. | Keep onboarding small and allow manual correction. |
| An outfit passes rules but feels wrong for the occasion. | Observe selections, rejections, swaps and confirmed wears. | Show the actual pieces and preserve control. Test dressier and more practical wardrobes. |
| Availability or variable output disrupts the journey. | Track surfaced errors, latency and fallback completions by mode. | Retain Local Rules and easy recovery. Treat the [AI gates](ai-evaluation.md) as technical readiness criteria before channel expansion. |
| Photos or metadata reveal more than intended. | Verify the local workflow, consent boundary and minimal provider inputs. | Default to local use and keep model outputs advisory. |
| Users wear suggestions but forget to log them. | Reconcile app and participant confirmations on day seven. | Keep repeat wears and missing reports explicit in the [counting rules](validation.md). |

Technical acceptance checks whether people can complete the workflow safely. Product success requires the proposed seven-day pilot to reach an average of two distinct recommended outfits confirmed worn per enrolled participant. Investigate onboarding, quality and logging before expanding scope.
