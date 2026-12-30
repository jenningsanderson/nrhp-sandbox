---
nrhp_ref: '89001949'
nrhp_refs_all:
- '89001949'
name: Moore, Miles C., House
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 720 Bryant
gers_id: 2fa75b9f-5371-4e01-bc78-a02c671ef334
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -118.3193226
lat: 46.0561372
eave_height_m: 8.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001949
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
  footprint_mismatch: Footprint larger fill 0.72 additions; Stick/spindle ornament simplified brackets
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: porch/balcony rail missing; added rail, Eastlake rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/89001949/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 89001949 — Moore, Miles C., House

720 Bryant, Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `2fa75b9f-5371-4e01-bc78-a02c671ef334`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3193226, 46.0561372); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Eastlake wood frame 2.5-story ~30x30 ft, projecting gabled bays stick/spindle ornament, cut stone foundation lattice skirt, drop siding corner boards fishscale upper gables, east porch screened sleeping porch/balcony spindle railing; photo south view ornate gables, wraparound porch, chimneys.

Photo status: Photos p.1 viewed: looking south, Eastlake house, porches/gables.

Footprint: Overture 2026-12-16.0, 27.4 x 20.3 m UV plan, fill 0.72, area 398 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch/balcony rail missing; added rail, Eastlake rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint larger fill 0.72 additions
- Stick/spindle ornament simplified brackets
