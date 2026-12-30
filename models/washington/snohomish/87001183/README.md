---
nrhp_ref: '87001183'
nrhp_refs_all:
- '87001183'
name: Miners Ridge Lookout
state: washington
county: Snohomish
county_slug: snohomish
city: Darrington
address: Darrington Ranger District in Glacier Peak Wilderness area 5 mi. W of Pacific Crest trail
gers_id: a161a775-72ca-49e2-9e79-299a80bd9025
status: finished
publishable: true
held_reason: null
lon: -121.0289089
lat: 48.2070036
eave_height_m: 9.0
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001183.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001183.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001183
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Tower legs simplified, cross-bracing omitted; Stair/catwalk not modelled; Terrain not modelled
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
    largest fix: tower cross-bracing/finial detail missing; added finial at cab apex, cab fenestration unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/87001183/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87001183 — Miners Ridge Lookout

Darrington Ranger District in Glacier Peak Wilderness area 5 mi. W of Pacific Crest trail, Darrington, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a161a775-72ca-49e2-9e79-299a80bd9025`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.0289089, 48.2070036); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story one-room 14x14 ft lookout cab held aloft by 20 ft creosoted timber tower on concrete piers, wraparound windows, pyramidal/hip cab roof.

Photo status: Photos p.1 viewed: cab on tall open timber tower, south/east elevations, hilltop.

Footprint: Overture 2026-12-16.0, 6.0 x 5.5 m UV plan, fill 1.00, area 33 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tower cross-bracing/finial detail missing; added finial at cab apex, cab fenestration unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Tower legs simplified, cross-bracing omitted
- Stair/catwalk not modelled
- Terrain not modelled
