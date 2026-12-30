---
nrhp_ref: '79002554'
nrhp_refs_all:
- '79002554'
name: Community Center and War Memorial Building
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 1611 Everett Ave.
gers_id: 2d7b1a9e-8a6f-46d9-abcc-6080060ba88a
status: finished
publishable: true
held_reason: null
lon: -122.2075701
lat: 47.9822133
eave_height_m: 11.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002554
quality:
  verdict: PASS
  score: 3.6
  mean: 3.6
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Barrel-vault canopy simplified to flat canopy slab; Basement rustication as foundation band
    only; Mission tile colour from text, B&W photo
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 4.0
    mean: 3.6
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 4.0
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.60;
    largest fix: string-course strata were under-read; added belt course at principal-story division, bay rhythm
    unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/79002554/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 79002554 — Community Center and War Memorial Building

1611 Everett Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.60. GERS `2d7b1a9e-8a6f-46d9-abcc-6080060ba88a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2075701, 47.9822133); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Three stories on high rusticated basement, 120x80 ft, red burlap brick, nine-bay south facade, central entrance with barrel-vault canopy/fanlight/double oak doors, string courses, paired sash second story, round-arch third story, shallow hipped pent roof in red mission tile.

Photo status: Photos p.1 viewed: long brick palazzo front, arched centre entry canopy, regular bays, low hip tile roof, chimney left.

Footprint: Overture 2026-12-16.0, 35.7 x 23.8 m UV plan, fill 1.00, area 848 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: string-course strata were under-read; added belt course at principal-story division, bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.60.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Barrel-vault canopy simplified to flat canopy slab
- Basement rustication as foundation band only
- Mission tile colour from text, B&W photo
