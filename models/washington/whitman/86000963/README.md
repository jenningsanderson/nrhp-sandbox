---
nrhp_ref: '86000963'
nrhp_refs_all:
- '86000963'
name: Leonard, T. A., Barn
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: S side of Old Moscow Hwy.
gers_id: 7785f31c-ecc1-45b9-b44f-0ea77bbca788
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence round-barn match; ships held, quality noted.'
lon: -117.1241951
lat: 46.70436
eave_height_m: 5.5
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000963
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence round-barn match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Segmented dome approximated pyramid; Silo interior not modelled
  gaps_count: 3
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
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: dome finial missing; added finial, round-barn rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/86000963/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 86000963 — Leonard, T. A., Barn

S side of Old Moscow Hwy., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `7785f31c-ecc1-45b9-b44f-0ea77bbca788`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1241951, 46.7043600); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Round barn 58 ft diameter, 45 ft high, Douglas fir frame low concrete foundation, green shiplap walls, segmented dome roof, large upper hay door X brace, small ground windows, silo/elevator centre. Footprint polygonal fill 0.78.

Photo status: Photos p.1 viewed: SE elevation, round barn dome roof, hay door, ground windows.

Footprint: Overture 2026-12-16.0, 21.2 x 21.0 m UV plan, fill 0.78, area 346 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: dome finial missing; added finial, round-barn rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence round-barn match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Segmented dome approximated pyramid
- Silo interior not modelled
