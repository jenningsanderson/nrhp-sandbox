---
nrhp_ref: '80002415'
nrhp_refs_all:
- '80002415'
name: Dean, A. J., House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 244 Woodland Ave.
gers_id: e0ee7971-4b1d-4447-85dc-b9da76bcd3b4
status: finished
publishable: true
held_reason: null
lon: -114.30347925999999
lat: 48.19770082
eave_height_m: 6.83
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002415
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'IDENTITY/FOOTPRINT FLAG: manifest confidence low, provisional. Single 18.3x8.9
    m polygon interpreted as stone entry+turret (SSE) + 11 m gable-front house + attached garage (NNW);
    split points and garage extent inferred from Section 7 + east-facade photo, not surveyed. Principal
    facade east long side (Woodland Ave), ridge across depth.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002415.py
model_file: models/montana/flathead/models-by-gers/e0ee7971-4b1d-4447-85dc-b9da76bcd3b4.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30347925999999
  lat: 48.19770082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000a48a0666d935cc0d10a671250194840bdf5ab4a6c935cc057e7bdd64a1948403b06bf686a935cc056cd188b4b1948408858b3846b935cc0d1f0c1c6501948400a48a0666d935cc0d10a671250194840
  bbox:
  - -114.3035523
  - 48.1975964
  - -114.3033697
  - 48.1977776
  index_anchor_offset_m: 2.04
---

# 80002415 — Dean, A. J., House

244 Woodland Ave., Kalispell, Flathead County, Montana.

Status **finished**. GERS `e0ee7971-4b1d-4447-85dc-b9da76bcd3b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002415.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large round turret, "grafted" onto a steep gable
- house is now covered with stucco and boards in a quasi-half-timber treatment
- east elevation features a one-story ashlar stone entry; this has a shed roof
- turret has a conical roof with "slate surface shingles-thatched"
- first floor east facade has four continuous casement windows forming a horizontal window band
- second story projects about 18" beyond the first story wall on this side

## Footprint mismatch

IDENTITY/FOOTPRINT FLAG: manifest confidence low, provisional. Single 18.3x8.9 m polygon interpreted as stone entry+turret (SSE) + 11 m gable-front house + attached garage (NNW); split points and garage extent inferred from Section 7 + east-facade photo, not surveyed. Principal facade east long side (Woodland Ave), ridge across depth.

## Gaps

- Manifest match confidence LOW / provisional — identity/footprint split inferred (see footprintMismatch)
- Garage position/extent tree-obscured in photos; NNW split of polygon inferred from text (chimney between house and garage, north door behind garage)
- Entry block partly hidden behind turret in east photo; size inferred
- Peak 12.7 m from photo gable-triangle proportion, corroborated by Overture total 12.95 m; eave 6.1 m (manifest 6.83)
- Interior-only photos pp.9-15 not used; pp.3/5 are Conrad Mansion/barn neighbours, not modeled
- Stucco/roof colors inferred from B&W photos + text materials

## Judge / review summary

_No judge/review summary recorded in index.yaml._
