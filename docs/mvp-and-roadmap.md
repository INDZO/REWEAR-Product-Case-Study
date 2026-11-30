# MVP and roadmap

## Now · Make the core loop dependable

REWEAR has an implemented garment-to-outfit journey, supported by manual editing, saved outfits, wear logging and shopping workflows. Wardrobe digitization and styling are the first two [RICE priorities](prioritization.md) because they work as a pair. The public guest demo opens a synthetic wardrobe and uses Local Rules.

- Keep background removal, editable labels and explicit offline recovery on the primary path. They protect completion when a provider call fails.
- Use the [AI evaluation](ai-evaluation.md) to focus the next quality pass on response rejection, multi-outfit reliability and differences between structural correctness and occasion fit.
- Keep shopping and purchase compatibility available as supporting journeys. A missing owned reference or unhelpful alternative warrants its own follow-up rather than a larger styling scope.

## Next · Test the wearing behavior

Run the [three-person, seven-day pilot](validation.md) after addressing or clearly handling the core quality failures. Measure starter-wardrobe completion, first usable outfit and confirmed actual wears. Compare reasons for rejection or edits with the lab findings. Use the earliest sustained drop-off to decide between reducing setup effort, improving recommendation relevance and simplifying wear confirmation.

Repeat technical checks with small, seasonal and uneven wardrobes, along with repeat runs by model. Review failures, latency and assisted completion before widening live access. Keep deterministic recovery available while provider behavior varies.

## Later · Expand on evidence

Explore deeper personalization or wardrobe organization when repeated use shows which context users supply and act on. Revisit automatic weekly planning only if participants both wear individual recommendations and describe a recurring multi-day planning problem. Test purchase support separately if participants repeatedly ask about how a new item complements their wardrobe. [PRD and scope](product-requirements.md)
