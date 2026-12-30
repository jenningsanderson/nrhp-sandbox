---
nrhp_ref: '14000168'
nrhp_refs_all:
- '14000168'
name: Star Route and Palouse Street Brick Road
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: Part of Maple & Palouse Sts.
gers_id: 017d1698-f2ff-4f04-9488-dd3cf74b65eb
status: held
publishable: false
held_reason: Structure/road segment only; footprint cannot represent full brick streets. Ships held as non-building
  segment.
lon: -117.1812582
lat: 46.7324188
eave_height_m: 0.35
total_height_m: 0.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000168
quality:
  verdict: HELD
  score: 2.7
  mean: 2.7
  held_reason: Structure/road segment only; footprint cannot represent full brick streets. Ships held as non-building
    segment.
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: true
  footprint_mismatch: Road is structure, not building; only footprint segment modelled; Full 631 ft streetscape
    not in footprint; Photos not digitized
  gaps_count: 3
  judge_scores:
    massing: 2.5
    openings: 2.0
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 2.7
  initial_scores:
    massing: 2.5
    openings: 2.0
    features: 2.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 2.6
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 2.0, features 3.0, materials 3.5, footprint fit 2.5, mean 2.70;
    largest fix: brick band/course emphasis added; road slab remains non-building segment.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/14000168/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 14000168 — Star Route and Palouse Street Brick Road

Part of Maple & Palouse Sts., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.70. GERS `017d1698-f2ff-4f04-9488-dd3cf74b65eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1812582, 46.7324188); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Brick road structure, not a building: vitrified brick-paved Palouse St 312 ft + Maple St 319 ft, 4-inch brick over crushed rock/concrete/sand substrata, edge crumbling, asphalt utility strip. Matched footprint is 17 m2 segment only; model is low brick road slab segment, explicitly non-building.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 6.0 x 2.9 m UV plan, fill 1.00, area 17 m2. Match confidence: medium; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: brick band/course emphasis added; road slab remains non-building segment.

Initial scores (stage 3): massing 2.5, openings 2.0, features 2.5, materials 3.5, footprint fit 2.5, mean 2.60.

Final scores (stage 5): massing 2.5, openings 2.0, features 3.0, materials 3.5, footprint fit 2.5, mean 2.70.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Structure/road segment only; footprint cannot represent full brick streets. Ships held as non-building segment.

## Gaps / inferred / unseen

- Road is structure, not building; only footprint segment modelled
- Full 631 ft streetscape not in footprint
- Photos not digitized
