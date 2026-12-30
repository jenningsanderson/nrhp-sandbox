---
nrhp_ref: '86000958'
nrhp_refs_all:
- '86000958'
name: Hartley, Roland, House
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 2320 Rucker Ave.
gers_id: 5e928e16-1457-4ea1-ae3b-0eb80431693b
status: finished
publishable: true
held_reason: null
lon: -122.2116931
lat: 47.986492
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000958
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Two-story portico simplified to full porch + columns (no separate portico roof mass); Corinthian/Ionic
    capitals simplified; Porte-cochere wrap simplified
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
    largest fix: portico/porch balcony rail missing; added rail, dormer/window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/86000958/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 86000958 — Hartley, Roland, House

2320 Rucker Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `5e928e16-1457-4ea1-ae3b-0eb80431693b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2116931, 47.9864920); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Neoclassical mansion: white bevelled clapboard, raised basement/full attic, hip roof with boxed cornice/modillions, gable dormers each roof plane (three front), central two-story east portico flat roof on paired Corinthian columns, one-story full-width porch/porte-cochere on Ionic columns, brick south chimney, west chamfered bay.

Photo status: Photos p.1 viewed: white mansion, colossal portico, balcony porch, hip roof dormers, chimneys.

Footprint: Overture 2026-12-16.0, 19.3 x 21.1 m UV plan, fill 0.83, area 338 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: portico/porch balcony rail missing; added rail, dormer/window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Two-story portico simplified to full porch + columns (no separate portico roof mass)
- Corinthian/Ionic capitals simplified
- Porte-cochere wrap simplified
