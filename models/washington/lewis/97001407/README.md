---
nrhp_ref: '97001407'
nrhp_refs_all:
- '97001407'
name: Chehalis Downtown Historic District
state: washington
county: Lewis
county_slug: lewis
city: Chehalis
address: Roughly bounded by Park, and Front Sts., Washington and Cascade Aves.
gers_id: 65e1ea52-6393-4279-913b-8384d988f4b8
status: held
publishable: false
held_reason: 'District entry: matched building identity unconfirmed; ships held, quality noted.'
lon: -122.9703701
lat: 46.6651681
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001407
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'District entry: matched building identity unconfirmed; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: 'District: matched contributing building unidentified; Other district buildings not modelled'
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: storefront transom row missing; added transoms, district commercial rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/97001407/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 97001407 — Chehalis Downtown Historic District

Roughly bounded by Park, and Front Sts., Washington and Cascade Aves., Chehalis, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `65e1ea52-6393-4279-913b-8384d988f4b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9703701, 46.6651681); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Historic district, not single building: brick/concrete commercial buildings brick/stone veneers cement detailing flat parapets cornices piers, storefronts, some stucco/pressed metal. Matched footprint is one unidentified contributing commercial building 267 m2; model that footprint only, district identity flagged.

Photo status: Photos p.1 viewed: 583-595 N Market Blvd district building storefront/upper windows facing W; matched building identity not confirmed.

Footprint: Overture 2026-12-16.0, 30.9 x 8.7 m UV plan, fill 1.00, area 267 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: storefront transom row missing; added transoms, district commercial rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: District entry: matched building identity unconfirmed; ships held, quality noted.

## Gaps / inferred / unseen

- District: matched contributing building unidentified
- Other district buildings not modelled
