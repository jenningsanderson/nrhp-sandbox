---
nrhp_ref: '82004288'
nrhp_refs_all:
- '82004288'
name: Marysville Opera House
state: washington
county: Snohomish
county_slug: snohomish
city: Marysville
address: 1225 3rd St.
gers_id: c5c13ee4-5968-4081-aebe-0da046ab4026
status: finished
publishable: true
held_reason: null
lon: -122.1807954
lat: 48.0511814
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004288
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: IOOF lettering not fabricated; Auditorium interior not modelled; Front/side bay counts redistributed
    on footprint edges
  gaps_count: 3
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
    largest fix: parapet IOOF band emphasis missing; added sign band below parapet (lettering not fabricated), bay
    rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/82004288/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004288 — Marysville Opera House

1225 3rd St., Marysville, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `c5c13ee4-5968-4081-aebe-0da046ab4026`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1807954, 48.0511814); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Three-story opera/IOOF hall, parapet with IOOF relief, central bay with small cornice below parapet, narrower side bays with door/sash ground, casements second, double sash third, entrance canopy; masonry commercial block.

Photo status: Photos p.1 viewed: south/east elevations, 3-story parapet block, arched upper windows, centre entry canopy.

Footprint: Overture 2026-12-16.0, 30.0 x 15.3 m UV plan, fill 1.00, area 458 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: parapet IOOF band emphasis missing; added sign band below parapet (lettering not fabricated), bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- IOOF lettering not fabricated
- Auditorium interior not modelled
- Front/side bay counts redistributed on footprint edges
