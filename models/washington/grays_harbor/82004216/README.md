---
nrhp_ref: '82004216'
nrhp_refs_all:
- '82004216'
name: Carnegie Library
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 621 K St.
gers_id: d76639b1-b27e-4ac8-8aa0-1a80124683a5
status: held
publishable: false
held_reason: 'Footprint fit 2.5: oversize library footprint; ships held, quality noted.'
lon: -123.8870004
lat: 46.9772137
eave_height_m: 8.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004216
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: oversize library footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: S7 sparse, form photo-led; Oversize footprint/additions
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: entrance sign band weak; added band, arch grid unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/82004216/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004216 — Carnegie Library

621 K St., Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `d76639b1-b27e-4ac8-8aa0-1a80124683a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8870004, 46.9772137); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Carnegie library brick concrete foundation; photo from intersection: 2-story brick block hip roof, central entrance, regular windows, chimney. Footprint 1058 m2 larger than library, likely addition/complex.

Photo status: Photos p.1 viewed: library hip roof, brick facade, entrance.

Footprint: Overture 2026-12-16.0, 34.2 x 37.5 m UV plan, fill 0.83, area 1058 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance sign band weak; added band, arch grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: oversize library footprint; ships held, quality noted.

## Gaps / inferred / unseen

- S7 sparse, form photo-led
- Oversize footprint/additions
