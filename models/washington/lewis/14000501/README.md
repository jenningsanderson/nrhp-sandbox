---
nrhp_ref: '14000501'
nrhp_refs_all:
- '14000501'
name: Lewis County Courthouse
state: washington
county: Lewis
county_slug: lewis
city: Chehalis
address: 351 NW. North St.
gers_id: 5f8bec6e-00aa-415b-a3e8-d0fef32ca37d
status: finished
publishable: true
held_reason: null
lon: -122.9693262
lat: 46.6617227
eave_height_m: 17.5
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000501
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Photos not digitized; Relief sculpture not fabricated; Mezzanine/atrium interior not modelled
  gaps_count: 3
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
    largest fix: bay pilasters missing; added pilasters, civic grid unchanged. Sculpture not fabricated.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/14000501/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 14000501 — Lewis County Courthouse

351 NW. North St., Chehalis, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `5f8bec6e-00aa-415b-a3e8-d0fef32ca37d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9693262, 46.6617227); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Beaux Arts courthouse concrete foundation/piers basement walls, brick/stone granite bronze/aluminum, multiple street entrances steps, floors/mezzanine, relief sculpture; inferred 4-story civic block from footprint/S7.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 48.3 x 26.7 m UV plan, fill 1.00, area 1289 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, civic grid unchanged. Sculpture not fabricated.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Relief sculpture not fabricated
- Mezzanine/atrium interior not modelled
