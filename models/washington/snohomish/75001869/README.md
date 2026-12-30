---
nrhp_ref: '75001869'
nrhp_refs_all:
- '75001869'
name: Rucker House
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 412 Laurel Dr.
gers_id: 41dfc3c0-4e0d-4f10-b5da-e9b10c654188
status: finished
publishable: true
held_reason: null
lon: -122.2241473
lat: 47.9728307
eave_height_m: 9.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001869
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Porte-cochere/rear wing simplified; Livery stable/cupola not modelled (separate building);
    Veranda return simplified to front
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
    largest fix: veranda balustrade missing; added rail, dormer/window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/75001869/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001869 — Rucker House

412 Laurel Dr., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `41dfc3c0-4e0d-4f10-b5da-e9b10c654188`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2241473, 47.9728307); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Brick masonry mansion main block three stories above high basement, balustraded 10 ft veranda across north facade returning sides, portico steps to first-story entrance, rear wing/porte-cochere, livery stable separate with mansard/cupola (not matched building). Photo: hip roof with gable dormers, chimneys, full veranda.

Photo status: Photos p.1 viewed: north front, veranda, hip roof/dormers, brick walls, chimneys.

Footprint: Overture 2026-12-16.0, 22.1 x 21.1 m UV plan, fill 0.84, area 391 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda balustrade missing; added rail, dormer/window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Porte-cochere/rear wing simplified
- Livery stable/cupola not modelled (separate building)
- Veranda return simplified to front
