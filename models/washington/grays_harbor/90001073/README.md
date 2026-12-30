---
nrhp_ref: '90001073'
nrhp_refs_all:
- '90001073'
name: Lytle, Joseph, Home
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 509 Chenault
gers_id: 7d2562fb-87cb-4b01-bc22-6b67b60ee7dc
status: finished
publishable: true
held_reason: null
lon: -123.8911979
lat: 46.9839842
eave_height_m: 8.8
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001073
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Cutaway bay/circular balcony simplified tower; Carriage house separate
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: veranda/balcony rail missing; added rail, Queen Anne rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/90001073/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90001073 — Lytle, Joseph, Home

509 Chenault, Hoquiam, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `7d2562fb-87cb-4b01-bc22-6b67b60ee7dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8911979, 46.9839842); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Queen Anne 2.5-story wood frame irregular multiple roofs porches bays sidings ornament, rectangular 35x50 ft stone foundation, clapboard first belt course, boxed eaves bargeboards stick/shingle gables, south two-story cutaway bay pedimented gable, veranda wrap pediment entry, circular balcony conical roof, carriage house separate.

Photo status: Photos p.1 viewed: front south facade, veranda/balcony, gables, steps.

Footprint: Overture 2026-12-16.0, 12.5 x 20.4 m UV plan, fill 0.85, area 217 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda/balcony rail missing; added rail, Queen Anne rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Cutaway bay/circular balcony simplified tower
- Carriage house separate
