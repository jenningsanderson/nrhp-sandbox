---
nrhp_ref: '86000815'
nrhp_refs_all:
- '86000815'
name: North Fork Guard Station No. 1142
state: washington
county: Lewis
county_slug: lewis
city: Randle
address: Randle Ranger Station, Gifford Pinchot National Forest
gers_id: 052efa42-b11c-4e3d-921b-7989dc398a89
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -121.7865887
lat: 46.4534867
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000815
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Complex buildings as one footprint; Garage/station identity merged
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: porch rail missing; added rail, rustic rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/86000815/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 86000815 — North Fork Guard Station No. 1142

Randle Ranger Station, Gifford Pinchot National Forest, Randle, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `052efa42-b11c-4e3d-921b-7989dc398a89`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.7865887, 46.4534867); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Guard station complex; garage 16x18 ft rectangular wood frame two-bay concrete foundation wood-shingle medium gable, vertical board doors hinged south gable; photo main facade/east gable rustic station cabin/garage, gable roofs, chimney, board siding.

Photo status: Photos p.1 viewed: north main facade/east gable, guard station buildings.

Footprint: Overture 2026-12-16.0, 13.1 x 12.9 m UV plan, fill 0.97, area 164 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, rustic rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Complex buildings as one footprint
- Garage/station identity merged
