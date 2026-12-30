---
nrhp_ref: '75001861'
nrhp_refs_all:
- '75001861'
name: McFadden, O. B., House
state: washington
county: Lewis
county_slug: lewis
city: Chehalis
address: 1639 Chehalis Ave.
gers_id: 7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -122.96637
lat: 46.6578965
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001861
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Log coursing approximated
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20;
    largest fix: veranda rail missing; added rail, log rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/75001861/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001861 — McFadden, O. B., House

1639 Chehalis Ave., Chehalis, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9663700, 46.6578965); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Large simple rectangular log cabin gable roof ridge parallel road, remodel shed dormer front, foundation posts, replaced windows/doors, full-width front veranda rear porch; photo NW/SW facades log walls, gable/dormer, veranda.

Photo status: Photos p.1 viewed: NW/SW back facades east, log house.

Footprint: Overture 2026-12-16.0, 31.7 x 15.8 m UV plan, fill 0.89, area 446 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail, log rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Log coursing approximated
