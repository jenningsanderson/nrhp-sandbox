---
nrhp_ref: '92001590'
nrhp_refs_all:
- '92001590'
name: Preston Hall
state: washington
county: Walla Walla
county_slug: walla_walla
city: Waitsburg
address: 600 Main St.
gers_id: effc285c-8f6c-4392-8535-7e3a368f799f
status: finished
publishable: true
held_reason: null
lon: -118.154597
lat: 46.266257
eave_height_m: 11.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001590
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Truncated hip simplified; Gym interior not modelled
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: portico pilasters missing; added bay pilasters, hall grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/92001590/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 92001590 — Preston Hall

600 Main St., Waitsburg, Walla Walla County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `effc285c-8f6c-4392-8535-7e3a368f799f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.1545970, 46.2662570); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Classical Revival brick hall/gym rectangular 84x70 ft extended portico/entry, concrete foundation walls 5 ft belt course, truncated hip roof paired chimneys, cast stone trim, gym balcony track interior; photo portico columns, hip roof, arched windows, raised basement.

Photo status: Photos p.1 viewed: Preston Hall portico, hip roof, brick facade.

Footprint: Overture 2026-12-16.0, 27.5 x 27.1 m UV plan, fill 0.92, area 685 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: portico pilasters missing; added bay pilasters, hall grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Truncated hip simplified
- Gym interior not modelled
