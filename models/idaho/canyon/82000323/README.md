---
nrhp_ref: '82000323'
name: Dewey, E. H., Stores
state: idaho
county: canyon
city: Nampa
address: 1013-15 1st. St., S.
gers_id: 574b820e-692d-42ba-a37e-2470747fea15
overture_version: 1
status: held
held_reason: 'awaiting independent judge'
footprintProblem: too-big
identity_confidence: medium
lon: -116.561515833
lat: 43.579498833
eave_height_m: 5.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000323
sculpt: sculpt.py
anchor:
  lon: -116.561515833
  lat: 43.579498833
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b35f77baf3235dc0d97c5c1b2aca45406878b306ef235dc053b131af23ca45409be61da7e8235dc0ad4d637b2dca4540c780ecf5ee235dc0ea04341136ca45407e1ea33cf3235dc053ce177b2fca45408429caa5f1235dc0cb660e492dca4540b35f77baf3235dc0d97c5c1b2aca4540
  bbox:
  - -116.561751
  - 43.579214
  - -116.561075
  - 43.579775
---

# 82000323 — Dewey, E. H., Stores

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

surviving First Street wing of L-shaped stores wrapping bank: 50ft frontage, 100ft deep, brick, stone-framed glass fronts, parapet wide low-peaked gable-like form between notches, stone cornice, frieze entablature on stylized Tuscan corner pilasters, mezzanine lights long band, two shopfronts symmetrical beveled inset centered entries glazed transomed doors, display windows stone bases. Photo view from north.

## Match decision

nearest merged downtown outline dist2.6m area1772m2; documented wing 15.2x30.5m inset at NW/front corner u5..20 v-20..10, remainder of merged block demoted. Identity medium: merged outline also contains adjacent commercial/bank fabric.
Anchor = footprint ring vertex-mean (-116.561515833, 43.579498833), never the NRHP point
(-116.561528195, 43.579756392000036). Overture 2026-12-16.0, GERS 574b820e-692d-42ba-a37e-2470747fea15 v1,
score 37.4, dist 2.6m, area 1772.5m2.
footprintProblem: too-big. Identity confidence: medium.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 137deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 5.2 m / total 6.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.34, 0.26, 1], roof [0.32, 0.3, 0.28, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: which end of merged outline is the wing is inferred from NRHP point/address; rear elevation unseen. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Demoted merged-block remainder shrunk from 30x32 m/3.4 m high to 17x18 m/1.35 m low plinth; documented 15.2x30.5 m store wing (inferred position in outline) now dominant; mezzanine band plain, no invented grid. footprintProblem: too-big. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.
