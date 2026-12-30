---
nrhp_ref: '75001847'
nrhp_refs_all:
- '75001847'
name: Klager, Hulda, Lilac Gardens
state: washington
county: Cowlitz
county_slug: cowlitz
city: Woodland
address: 115 S. Pekin Rd.
gers_id: a08968f8-5f57-4b04-a56c-4b11593e8ccf
status: held
publishable: false
held_reason: 'Footprint fit 2.0: 30 m2 footprint cannot represent house/barn/gardens; ships held pending rematch.'
lon: -122.7533259
lat: 45.8972037
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001847
quality:
  verdict: HELD
  score: 2.8
  mean: 2.8
  held_reason: 'Footprint fit 2.0: 30 m2 footprint cannot represent house/barn/gardens; ships held pending rematch.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint identity uncertain: house/barn/windmill/tower separate; Garden landscape not modelled'
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 2.0
    mean: 2.8
  initial_scores:
    massing: 2.5
    openings: 3.0
    features: 2.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 2.7
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.0, features 3.0, materials 3.5, footprint fit 2.0, mean 2.80;
    largest fix: eave brackets added; small outbuilding rhythm unchanged. Windmill/tower not fabricated on footprint.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/75001847/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001847 — Klager, Hulda, Lilac Gardens

115 S. Pekin Rd., Woodland, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.80. GERS `a08968f8-5f57-4b04-a56c-4b11593e8ccf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.7533259, 45.8972037); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Lilac Gardens property: two-story frame house, small barn 15x30 ft, windmill 60 ft, water tower 40 ft, outbuildings; matched footprint 30 m2 small square, likely outbuilding/pump structure, not house/barn. Photo shows barn, windmill, water tower.

Photo status: Photos p.1 viewed: barn, windmill, water tower from north.

Footprint: Overture 2026-12-16.0, 5.7 x 5.3 m UV plan, fill 1.00, area 30 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: eave brackets added; small outbuilding rhythm unchanged. Windmill/tower not fabricated on footprint.

Initial scores (stage 3): massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint fit 2.0, mean 2.70.

Final scores (stage 5): massing 2.5, openings 3.0, features 3.0, materials 3.5, footprint fit 2.0, mean 2.80.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: 30 m2 footprint cannot represent house/barn/gardens; ships held pending rematch.

## Gaps / inferred / unseen

- Footprint identity uncertain: house/barn/windmill/tower separate
- Garden landscape not modelled
