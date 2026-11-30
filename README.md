<img src="assets/rewear.svg" alt="" width="44" />

# REWEAR

**More outfits. Less shopping.**

A digital wardrobe for people who sometimes get stuck choosing what to wear. REWEAR turns garment photos into an editable wardrobe and suggests outfits made from the clothes users already own.

[Try the guest demo](https://rewear-pilot.onrender.com/) · [Watch the 75-second walkthrough](https://github.com/INDZO/REWEAR-Product-Case-Study/releases/tag/walkthrough-v2) · [Inspect the AI evaluation](docs/ai-evaluation.md)

[![REWEAR product walkthrough cover featuring a synthetic outfit](assets/walkthrough.jpg)](https://github.com/INDZO/REWEAR-Product-Case-Study/releases/download/walkthrough-v2/REWEAR_Walkthrough_v2.mp4)

## My contribution

I took responsibility for delivering the functional MVP. I translated the concept into a shared wardrobe model and working upload, styling and shopping flows. I implemented the Gemini integration and Local Rules path, verified the workflows, prepared the hosted demo and produced the walkthrough and pitch materials. The discovery synthesis, problem framing, RICE ranking and proposed pilot were team work. The follow-up evaluation connects those product requirements to measured behavior across both live models and the fallback.

**Level Up Academy team project** · **Five reported discovery conversations** · **Seven capabilities scored** · **39 synthetic evaluation scenarios**

## The problem we chose to solve

We set out to understand why people sometimes struggle to put together outfits from clothes they already own. The team asked people to walk through the last time they dressed for a concrete occasion. Familiar colors and combinations helped, practicality sometimes settled a choice, and some people decided quickly. In one account, the hardest styling decision was finding a suitable top for a conference. The longer search for trousers happened while shopping.

We focused on young adults with a workable wardrobe who occasionally need a different look for a real occasion. The product promise is to help them find a suitable combination with less effort. [Research-to-decision map](research/anonymized-research-synthesis.md) · [Product requirements](docs/product-requirements.md)

## What we built and why

**Digitize → style → review → wear.** Upload a photo, review a local cutout and editable garment labels, then ask for a look based on the active wardrobe. The Stylist returns an editable outfit with the actual garments. Saved outfits and wear logging let the team follow the journey beyond the recommendation.

Wardrobe digitization (**16.00**) and the AI Stylist (**14.40**) led the RICE ranking because each makes the other useful. Manual styling, shopping advice and purchase compatibility support that loop. Weekly planning was deferred until individual recommendations show repeated value. [RICE rationale](docs/prioritization.md) · [MVP scope and roadmap](docs/mvp-and-roadmap.md)

<img src="assets/garment-review.jpg" width="430" alt="Reviewing editable garment classification after background removal" /> <img src="assets/outfit.jpg" width="430" alt="An outfit recommendation using garments from the synthetic wardrobe" />

## How we tested the AI

A React and TypeScript interface sends requests to FastAPI. The server filters owned and available clothes before calling Gemini or Local Rules and validates recommendations against the current wardrobe before showing a draft. Background removal runs locally. Image classification is optional and its labels are editable. [Architecture and trade-offs](docs/technical-overview.md)

Across **39 synthetic scenarios**, both Gemini models delivered usable results on **12 of 14** paired requests. Gemini 3.5 Flash-Lite had a **1.92 s median** versus **4.98 s** for 3.1. Local Rules delivered **10 of 10** paired recommendations, with weaker occasion fit on the test proxies. The app rejected both models’ answers to the same two-outfit request and lost the coat constraint in a shopping follow-up. The pilot should keep Local Rules one action away while those cases are improved. [Full results, dataset and runner](docs/ai-evaluation.md)

## What counts as success

The proposed seven-day pilot asks whether three participants actually wear the suggestions they receive. **Weekly Outfits Worn per User** counts distinct confirmed AI-recommended outfits worn per enrolled participant. The proposed target is an average of two, or six confirmed participant–outfit pairs across the cohort. Technical evaluation is complete for the documented synthetic suite. The pilot has yet to run. [Pilot protocol and decision rules](docs/validation.md)

**Now** improve multi-outfit reliability and preserve an explicit recovery path. **Next** observe the first drop-off between adding clothes and wearing a suggested outfit. **Later** revisit planning and personalization if those behaviors justify it. The evaluation reinforced a practical lesson: an outfit can pass the app’s rules and still miss what feels right for the occasion.
