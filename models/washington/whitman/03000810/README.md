---
nrhp_ref: 03000810
nrhp_refs_all:
- 03000810
name: U.S. Post Office--Pullman
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: SE 245 Paradise St.
gers_id: a25ecca0-635a-444e-8dcb-72092b73eac3
status: finished
publishable: true
held_reason: null
lon: -117.1803508
lat: 46.7286972
eave_height_m: 6.8
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000810
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Match name Paradise Creek medium; Balustrade/vestibule simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: bay pilasters missing; added pilasters, symmetrical arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/03000810/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 03000810 — U.S. Post Office--Pullman

SE 245 Paradise St., Pullman, Whitman County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a25ecca0-635a-444e-8dcb-72092b73eac3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1803508, 46.7286972); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story post office raised basement flat roof, symmetrical facade projecting central entry, rhythmic multi-pane windows blind brick arch/soldier course/terra cotta keystone/sandstone sills, west mail vestibule shed wing/loading dock, Neoclassical pedimented architrave balustraded parapet.

Photo status: Photos p.1 viewed: brick facade arched windows, central entry, parapet.

Footprint: Overture 2026-12-16.0, 26.1 x 20.2 m UV plan, fill 0.90, area 474 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, symmetrical arch rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Match name Paradise Creek medium
- Balustrade/vestibule simplified
