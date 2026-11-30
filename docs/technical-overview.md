# Technical overview

REWEAR turns a photo into a structured wardrobe item, then uses the active wardrobe to suggest combinations and evaluate potential purchases. The main engineering choice was to keep wardrobe facts and permissions in application code while allowing an optional model to propose labels and recommendations.

```mermaid
flowchart LR
    UI["React and TypeScript UI"] --> API["FastAPI · same-origin API"]
    API --> DB["Profile, garments and outfits"]
    API --> IMG["Pillow · U²-NetP cutout · WebP"]
    IMG --> STORE["Profile-scoped image storage"]
    DB --> CONTEXT["Eligible wardrobe and request context"]
    CONTEXT --> RULES["Local Rules"]
    CONTEXT --> AI["Optional Gemini · structured response"]
    RULES --> CHECK["Validate against current wardrobe"]
    AI --> CHECK
    CHECK --> UI
```

## Frontend, backend and data model

React and TypeScript support responsive wardrobe, styling and shopping workflows. FastAPI validates inputs and derives the active profile. SQLAlchemy models separate photos and garments, link outfits to owned garment IDs, and store shopping conversations, saved ideas, wear counts and basic product events. An outfit can change when its source wardrobe changes. Local mode uses SQLite and files, while the hosted demonstration uses a Render container with Supabase Auth, PostgreSQL and private object storage. Local profiles share a trusted device boundary. Hosted users have separate signed-in sessions and authorized photo access.

## From garment to recommendation

| Capability | User problem and design trade-off |
| --- | --- |
| Photo processing | A cluttered background makes a wardrobe hard to scan. Local U²-NetP produces cutouts after normalization and re-encoding. Users can retain the original if the cutout fails. Fine edges and complex backgrounds can still need correction. |
| Garment classification | Manually tagging a wardrobe takes effort. Optional Gemini proposes structured garment attributes after the user consents to send the isolated image. Labels stay editable. Offline mode offers manual entry. Duplicate photos may reuse a prior classification in the same profile. |
| Stylist | Matching separate pieces for a real occasion can be slow. The server filters available owned garments, passes bounded context and validates returned IDs and outfit structure. Drafts can be edited or discarded. Local Rules ranks and assembles pieces from the same wardrobe. |
| Shopping Assistant | A purchase is more useful if it works with what the user already owns. The assistant takes a fresh wardrobe snapshot, bounded conversation context and optional budget preferences. Local Rules covers common requests. Recommendations are hypothetical and do not add owned items. |
| Purchase compatibility | A user wants a second opinion about a specific garment. The application uses reviewed attributes, compatible owned categories and similar items to produce pairings and duplication signals. Fit means wardrobe compatibility, with no body-fit or sizing prediction. |

### Recommendation flow

```mermaid
sequenceDiagram
    actor User
    participant App
    participant Wardrobe
    participant Gemini
    User->>App: Request a look with constraints
    App->>Wardrobe: Read active profile and eligible garments
    alt Live selected and feasible
        App->>Gemini: Send scoped context and output schema
        Gemini-->>App: Return proposed garment references
    else Local Rules selected
        App->>App: Rank and assemble owned garments
    end
    App->>Wardrobe: Revalidate ownership and availability
    App-->>User: Return an editable draft or explain the failure
    opt Live call unavailable
        User->>App: Explicitly retry with Local Rules
    end
```

### Reliability and privacy

Gemini runs behind a server adapter, with no model tools and a constrained JSON schema. The server checks that output is still valid after generation, including owned references, availability and required outfit structure. The application handles provider timeouts and free-tier limits with a bounded retry and a separate explicit Local Rules choice. A provider error is surfaced rather than silently changing the mode. Local Rules and manual entry keep a usable path on a network outage.

Only the relevant input crosses the provider boundary. Photo classification sends an isolated garment image after consent. Styling and shopping use structured metadata and the supplied prompt. The UI displays text and suggestions for review. A constrained schema reduces malformed output, and a wardrobe check reduces invented references. Those controls cannot guarantee good styling, unbiased choices or correct visual classification. Local deletion and provider retention are separate.

### Model selection

The application supports Gemini 3.5 Flash-Lite and 3.1 Flash-Lite through the same schema-bound adapter. The comparison uses the same synthetic app inputs, disables cross-model retry and measures the latency–quality trade-off. Availability, strict output validity and performance on the active wardrobe matter more for the first pilot than broad model capabilities. Provider quotas are project- and model-dependent. [Evaluation](ai-evaluation.md) · [Gemini rate limits](https://aistudio.google.com/docs/rate-limits) · [Gemini pricing](https://aistudio.google.com/docs/pricing)

### Engineering limits

The benchmark uses one disposable Mac process per model and a synthetic wardrobe. Hosted cold starts, concurrent traffic, device camera behavior and large real wardrobes can change the experience. The reference architecture deliberately stays at the product boundary. [Live guest demo](https://rewear-pilot.onrender.com/) · [Implementation repository, private](https://github.com/INDZO/REWEAR/tree/portfolio-source)
