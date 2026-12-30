---
nrhp_ref: '85003016'
nrhp_refs_all:
- '85003016'
name: Longview Community Church
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 2323 Washington Way
gers_id: 5c32c872-80f5-480e-8af4-eea8966ffaf1
status: held
publishable: false
held_reason: 'Footprint fit 2.0: complex footprint fill 0.41; ships held, quality noted.'
lon: -122.9499997
lat: 46.1341011
eave_height_m: 7.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003016
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: complex footprint fill 0.41; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint fill 0.41 complex/campus; Photo distant, detail S7-limited; Truss roof interior
    not modelled
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: entrance sign/frieze band missing; added band, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003016/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003016 — Longview Community Church

2323 Washington Way, Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `5c32c872-80f5-480e-8af4-eea8966ffaf1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9499997, 46.1341011); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Community church auditorium 800 seats unfinished basement, concrete perimeter walls steel trusses wood purlins roof; photo distant across lake: low gabled auditorium/church among trees, annexes. Footprint complex fill 0.41.

Photo status: Photos p.1 viewed: north/west elevations across lake, distant low church mass.

Footprint: Overture 2026-12-16.0, 66.3 x 53.9 m UV plan, fill 0.41, area 1455 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance sign/frieze band missing; added band, arch rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.00.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: complex footprint fill 0.41; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.41 complex/campus
- Photo distant, detail S7-limited
- Truss roof interior not modelled
