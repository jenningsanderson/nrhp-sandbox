---
nrhp_ref: '78002773'
nrhp_refs_all:
- '78002773'
name: Swalwell Cottage
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 2712 Pine St.
gers_id: e007a682-0157-4f4e-b3e4-ef4a89ceba39
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.1927181
lat: 47.981212
eave_height_m: 4.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002773
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Jerkinhead rear simplified to gable; Bevel bays/small gables simplified; Footprint smaller
    than 55 ft dimension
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
    largest fix: veranda rail missing; added rail, symmetrical rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/78002773/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 78002773 — Swalwell Cottage

2712 Pine St., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `e007a682-0157-4f4e-b3e4-ef4a89ceba39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1927181, 47.9812120); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: 1.5-story Stick/Shingle cottage ~55x28 ft, rectangular, concrete foundation, medium gable roof hipped/jerkinhead rear, near-symmetrical facade, entry offset right with transom flanked by bevel-bay windows, shingled pedimented main gable over smaller gables, veranda.

Photo status: Photos p.1 viewed: east facade, steep front gable, veranda, bay windows, centre steps.

Footprint: Overture 2026-12-16.0, 12.2 x 8.3 m UV plan, fill 1.00, area 101 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail, symmetrical rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Jerkinhead rear simplified to gable
- Bevel bays/small gables simplified
- Footprint smaller than 55 ft dimension
