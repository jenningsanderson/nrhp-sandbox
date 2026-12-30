---
nrhp_ref: '79002529'
nrhp_refs_all:
- '79002529'
name: Evergreen Hotel
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 500 Main St.
gers_id: eb209632-ede8-4929-80e9-f854426ee01d
status: finished
publishable: true
held_reason: null
lon: -122.6721057
lat: 45.6252229
eave_height_m: 19.0
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002529
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Balconies/projecting tile roofs simplified to bands; Corner bay massing in footprint polygon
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
    largest fix: belt course at tile-roof story missing; added band, arch grid unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/79002529/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 79002529 — Evergreen Hotel

500 Main St., Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `eb209632-ede8-4929-80e9-f854426ee01d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6721057, 45.6252229); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Multi-story hotel (photo 6 stories), Spanish-tile projecting roof forms at fifth story, round-arch window/balcony motifs, regular hotel windows, ground storefront/entrance, flat/hipped tile roofline, light stucco/brick walls.

Photo status: Photos p.1 viewed: southeast view Fifth/Main, tall hotel block, tile roof accents, corner tower-like bay.

Footprint: Overture 2026-12-16.0, 45.6 x 30.5 m UV plan, fill 0.90, area 1249 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belt course at tile-roof story missing; added band, arch grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Balconies/projecting tile roofs simplified to bands
- Corner bay massing in footprint polygon
