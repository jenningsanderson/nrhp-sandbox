---
nrhp_ref: '83003322'
nrhp_refs_all:
- '83003322'
name: Elks Building
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 916 Main St.
gers_id: daddcba3-d0ea-4388-a859-b2d4cac4d30d
status: finished
publishable: true
held_reason: null
lon: -122.6718927
lat: 45.6286189
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003322
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Oriel/urns simplified; One-story addition roofed at main eave
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: pavilion pilaster rhythm missing; added bay pilasters, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/83003322/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 83003322 — Elks Building

916 Main St., Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `daddcba3-d0ea-4388-a859-b2d4cac4d30d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6718927, 45.6286189); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Three-story brick Elks lodge rectangular, one-story south addition, storefronts/awnings Main St, corbelled arch door, concrete cornice, pavilion bay with quoined surround/spandrel/urns, third-floor oriel window, bracketed cornice/parapet.

Photo status: Photos p.1 viewed: east/north facades, corner pavilion/oriel, awnings, parapet.

Footprint: Overture 2026-12-16.0, 30.6 x 16.5 m UV plan, fill 0.97, area 490 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: pavilion pilaster rhythm missing; added bay pilasters, arch rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Oriel/urns simplified
- One-story addition roofed at main eave
