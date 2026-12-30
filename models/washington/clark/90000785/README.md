---
nrhp_ref: '90000785'
nrhp_refs_all:
- '90000785'
name: Stanger, John, House
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 9213 Evergreen Hwy.
gers_id: 0b812929-0a0b-410f-a25b-ab6e5f0ee7b9
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -122.5783936
lat: 45.6065598
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000785
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Rear kitchen wing in footprint; Scroll brackets simplified
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch rail missing; added rail, vernacular rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/90000785/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90000785 — Stanger, John, House

9213 Evergreen Hwy., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `0b812929-0a0b-410f-a25b-ab6e5f0ee7b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.5783936, 45.6065598); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Vernacular plank/weatherboard house 1.5 stories, brick foundation/piers, wood shake gable roof, central brick chimney corbelled cap, paneled door, one-over-one sash, open hip-roof facade porch square posts/scroll brackets, rear kitchen wing drop siding gable.

Photo status: Photos p.1 viewed: south/east facades, porch across front, gable roof, chimney.

Footprint: Overture 2026-12-16.0, 13.6 x 9.1 m UV plan, fill 0.99, area 123 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, vernacular rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Rear kitchen wing in footprint
- Scroll brackets simplified
