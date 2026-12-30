---
nrhp_ref: '98000282'
nrhp_refs_all:
- '98000282'
name: Chumasero--Smith House
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 310 W. 11th St.
gers_id: fc63e3b3-59a4-44bd-830d-2da9f1cdd6b6
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.6744593
lat: 45.6298063
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000282
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match (exact address far point); Bellcast pyramid simplified to straight pyramid;
    Dormer in pyramid slope approximate
  gaps_count: 3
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
    largest fix: porch rail missing; added rail, symmetric rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/98000282/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 98000282 — Chumasero--Smith House

310 W. 11th St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `fc63e3b3-59a4-44bd-830d-2da9f1cdd6b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6744593, 45.6298063); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rectangular house, horizontal bevel siding/corner boards, bellcast pyramidal roof; photo: 2.5-story, full-width porch with columns/rail, central dormer/gable in pyramid roof, symmetric windows, steps.

Photo status: Photos p.1 viewed: south facade, pyramid roof/dormer, wrap porch.

Footprint: Overture 2026-12-16.0, 20.0 x 14.1 m UV plan, fill 1.00, area 282 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, symmetric rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Low-confidence match (exact address far point)
- Bellcast pyramid simplified to straight pyramid
- Dormer in pyramid slope approximate
