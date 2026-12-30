---
nrhp_ref: '85003013'
nrhp_refs_all:
- '85003013'
name: Big Four Furniture Building
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1329 Commerce Ave.
gers_id: 94bf3665-b77b-4d7b-bc8d-24a9f948e629
status: finished
publishable: true
held_reason: null
lon: -122.9345828
lat: 46.1377694
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003013
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Rear addition roofed at main eave; Sign lettering not fabricated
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
    largest fix: vertical pilaster/spandrel rhythm missing; added bay pilasters, tall openings unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003013/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003013 — Big Four Furniture Building

1329 Commerce Ave., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `94bf3665-b77b-4d7b-bc8d-24a9f948e629`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9345828, 46.1377694); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Commercial building appearing three stories but two + mezzanine, vertical spandreled openings combining mezzanine/second windows, ground belt course/lintel spanning 50 ft, paneled entrance + central glazed store entrance, rear one-story addition; photo east elevation light stucco, tall narrow windows, storefront/sign band.

Photo status: Photos p.1 viewed: east elevation, tall spandrel windows, storefront.

Footprint: Overture 2026-12-16.0, 36.8 x 23.1 m UV plan, fill 0.81, area 686 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: vertical pilaster/spandrel rhythm missing; added bay pilasters, tall openings unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Rear addition roofed at main eave
- Sign lettering not fabricated
