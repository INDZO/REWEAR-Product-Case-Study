<img src="assets/rewear.svg" alt="" width="44" />

# REWEAR

**More outfits. Less shopping.**

REWEAR helps people turn the clothes they already own into outfits they would actually wear. I took responsibility for delivering the functional MVP for our team project in the Level Up Academy Product Management module.

[Try the live MVP](https://rewear-pilot.onrender.com/) · [Walkthrough](https://github.com/INDZO/REWEAR-Product-Case-Study/releases/tag/walkthrough-v2) · [Technical implementation (private)](https://github.com/INDZO/REWEAR/tree/portfolio-source) · [Research](research/anonymized-research-synthesis.md) · [RICE](docs/prioritization.md) · [Pilot plan](docs/validation.md)

[![REWEAR walkthrough cover with the project wordmark and a synthetic outfit](assets/walkthrough.jpg)](https://github.com/INDZO/REWEAR-Product-Case-Study/releases/download/walkthrough-v2/REWEAR_Walkthrough_v2.mp4)

[Play or download the 75-second walkthrough](https://github.com/INDZO/REWEAR-Product-Case-Study/releases/download/walkthrough-v2/REWEAR_Walkthrough_v2.mp4)

## From outfit friction to a testable opportunity

For young people who want to dress appropriately for different occasions, finding and matching suitable pieces from their existing wardrobe can take more time and effort than they are willing to spend. As a result, they rely on familiar combinations or make compromises.

We initially focused on people who struggle to combine clothes. The team summary of **five qualitative conversations** complicated that starting point. People already had useful routines. Familiar colors made decisions easier, practicality often settled the choice, and some participants chose quickly. We refined the opportunity to helping people who occasionally get stuck find a better combination without adding more work to getting dressed.

We asked people to describe the last time they dressed for a specific occasion, then walked through what they considered, what slowed them down, and what they ultimately wore. In one example, dressing for a restaurant meant choosing familiar dark trousers and a jacket for warmth. In another, choosing a top for a startup conference was difficult. The longer search for trousers took place in shops, so it belongs to purchase effort. These cases illustrate the kinds of friction we heard about. The source materials do not establish whether the two detailed cases were part of the original five. [Interview guide](research/interview-guide.md) · [Evidence and limitations](research/anonymized-research-synthesis.md)

## The narrow use case

Luka, our fictional composite persona, wants to look appropriate for an occasion and get out the door on time. When the outfit he had in mind falls through, he falls back on a reliable combination. The product opportunity is the moment between those two decisions.

<img src="assets/luka-before.jpg" width="190" alt="Fictional Luka considering an outfit" /> <img src="assets/luka-after.jpg" width="190" alt="Fictional Luka in a coordinated outfit" />

*Illustrations created for the project. Luka is a fictional composite.*

| User need | Product response |
| --- | --- |
| **Organize** what I have | Create a searchable wardrobe from photos, with editable garment attributes. |
| **Style** it for a specific occasion | Suggest outfits assembled from the user's available clothes, then let them swap pieces, edit and save. |
| **Shop intentionally** | Check how a potential purchase works with owned pieces and save ideas to a shopping list. |

## Why we paired the wardrobe and the stylist

Our final RICE exercise evaluated seven capabilities in a four-week planning scenario. Wardrobe digitization ranked first (**16.00**), followed by the AI Stylist (**14.40**). They form one workflow. Digitization gives the stylist accurate wardrobe context, and the recommendation gives the user a reason to add clothes in the first place. Weekly outfit planning ranked last (**2.00**) and would add scheduling effort before we know whether people wear even a single suggestion. This ranking records priorities for validation. The project record does not date it as a pre-development decision. [RICE assumptions and table](docs/prioritization.md)

The working MVP takes a user from taking a garment photo through automatic background removal, reviewing classification, and saving it to the wardrobe. They can ask for a look, review the owned items in the suggestion, edit the combination, and record a wear after trying it. The prototype also includes manual outfit building, wardrobe-aware shopping, photo-based purchase compatibility, a shopping list, and saved outfits. Those workflows broaden the demo. The first experiment focuses on digitizing a small wardrobe and wearing recommendations. [MVP scope and roadmap](docs/mvp-and-roadmap.md)

![Working REWEAR wardrobe populated with synthetic garment photos](assets/wardrobe.jpg)

## The behavior that matters

**Will people who experience outfit friction actually wear something REWEAR recommends?** The functioning MVP lets us observe that behavior. Today we have technical verification and qualitative discovery. The proposed behavioral pilot has no reported results.

Enroll **three participants for seven days**. Help them digitize a starter wardrobe, have them generate recommendations for real occasions, and confirm each wear through the wear control and a day-seven conversation. Track **Weekly Outfits Worn per User**. Count each distinct recommended garment combination once per participant and divide confirmed wears by everyone enrolled, including anyone who stops during onboarding. The proposed target is **two distinct recommended outfits per participant on average**, or six confirmed user–outfit pairs across the three participants. The follow-up will help us see whether any shortfall came from getting clothes into the app, the quality of suggestions, or recording actual wear. [Protocol, counting rules and diagnostics](docs/validation.md)

## My contribution

I took responsibility for turning our team's concept into the functional MVP. I implemented the wardrobe and styling workflows around one shared data model, integrated Gemini with an offline option, and tested how uploads, outfit generation, and shopping recommendations worked together. I prepared and verified the free hosted demo and produced the product walkthrough and pitch materials. The interview synthesis, problem definition, prioritization, and proposed pilot are team work. The project record supports my responsibility for delivery, and I describe research findings as team findings.

Delivering the build made the next decision more concrete. We can now observe where people stop: uploading clothes, generating a suggestion, choosing to wear it, or remembering to log it. Those are different problems with different fixes. The small pilot is designed to tell us which one to investigate first.
