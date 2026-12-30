---
nrhp_ref: '85003024'
nrhp_refs_all:
- '85003024'
name: Tyni Building
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1166 Commerce Ave.
gers_id: 7d0d1b88-36d3-42f0-bcb3-89fca190589f
status: finished
publishable: true
held_reason: null
lon: -122.9348005
lat: 46.1350995
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003024
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Multi-pane transom simplified; Recessed entries simplified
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
    largest fix: ground transom row missing; added transoms, upper rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003024/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003024 — Tyni Building

1166 Commerce Ave., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `7d0d1b88-36d3-42f0-bcb3-89fca190589f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9348005, 46.1350995); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story commercial 50x76 ft, concrete second belt course/continuous sill/projecting cornice, ground transom windows large central 14-pane sash flanked 6-pane, recessed shop entries; photo brick upper band windows, storefronts/transoms, parapet.

Photo status: Photos p.1 viewed: north/west elevations, brick commercial, transom storefronts.

Footprint: Overture 2026-12-16.0, 27.3 x 15.6 m UV plan, fill 0.88, area 377 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: ground transom row missing; added transoms, upper rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Multi-pane transom simplified
- Recessed entries simplified
