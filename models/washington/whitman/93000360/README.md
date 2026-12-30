---
nrhp_ref: '93000360'
nrhp_refs_all:
- '93000360'
name: Oakesdale City Hall
state: washington
county: Whitman
county_slug: whitman
city: Oakesdale
address: E. 101 Steptoe
gers_id: 75d04167-7154-42bd-8632-d124682fefff
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex oversize footprint fill 0.57; ships held, quality noted.'
lon: -117.2421206
lat: 47.127967
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000360
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex oversize footprint fill 0.57; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Complex footprint fill 0.57 far larger than facade; Siren frame not modelled
  gaps_count: 2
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
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: corbelled parapet/sign band weak; added band, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/93000360/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 93000360 — Oakesdale City Hall

E. 101 Steptoe, Oakesdale, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `75d04167-7154-42bd-8632-d124682fefff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.2421206, 47.1279670); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Vernacular Romanesque Revival brick city hall, arched fenestration, corbelled parapet, five chimneys, rear frame doorway cast iron column; photo facade looking south: narrow 3-story brick tower-like front, arched windows, parapet, siren frame on roof.

Photo status: Photos p.1 viewed: facade south, brick arched windows, parapet.

Footprint: Overture 2026-12-16.0, 36.1 x 49.6 m UV plan, fill 0.57, area 1015 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: corbelled parapet/sign band weak; added band, arch rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex oversize footprint fill 0.57; ships held, quality noted.

## Gaps / inferred / unseen

- Complex footprint fill 0.57 far larger than facade
- Siren frame not modelled
