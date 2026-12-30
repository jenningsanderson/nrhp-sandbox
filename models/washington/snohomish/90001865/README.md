---
nrhp_ref: '90001865'
nrhp_refs_all:
- '90001865'
name: Suiattle Guard Station
state: washington
county: Snohomish
county_slug: snohomish
city: Darrington
address: Suiattle R. E of Buck Cr., Mt. Baker--Snoqualmie NF
gers_id: 78385e4c-e36f-44f3-9e48-c64094a65248
status: held
publishable: false
held_reason: 'Footprint fit 2.0: 18 m2 footprint cannot be main guard-station cabin; ships held pending rematch.'
lon: -121.320588
lat: 48.2621628
eave_height_m: 2.9
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001865.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001865.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001865
quality:
  verdict: HELD
  score: 3.0
  mean: 3.0
  held_reason: 'Footprint fit 2.0: 18 m2 footprint cannot be main guard-station cabin; ships held pending rematch.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Matched footprint far smaller than guard station cabin; likely outbuilding; Complex buildings
    not modelled; Low-confidence match
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  initial_scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 2.0
    mean: 2.9
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.0, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00;
    largest fix: chimney cap missing; added cap, cabin rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/90001865/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90001865 — Suiattle Guard Station

Suiattle R. E of Buck Cr., Mt. Baker--Snoqualmie NF, Darrington, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.00. GERS `78385e4c-e36f-44f3-9e48-c64094a65248`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.3205880, 48.2621628); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rustic guard station complex: log/wood office-living cabin with shake roof and hipped porch, garage 16x20 ft with 10 ft bay, barn/toilet/radio tower separate. Matched footprint is only 18 m2 (small outbuilding/toilet scale), low-confidence, 121 m from NRHP point — identity questionable.

Photo status: Photos p.1 viewed: log cabin with steep gable/porch left, small shed right, forest clearing.

Footprint: Overture 2026-12-16.0, 4.6 x 4.0 m UV plan, fill 0.98, area 18 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: chimney cap missing; added cap, cabin rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.0, features 3.0, materials 3.5, footprint fit 2.0, mean 2.90.

Final scores (stage 5): massing 3.0, openings 3.0, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: 18 m2 footprint cannot be main guard-station cabin; ships held pending rematch.

## Gaps / inferred / unseen

- Matched footprint far smaller than guard station cabin; likely outbuilding
- Complex buildings not modelled
- Low-confidence match
