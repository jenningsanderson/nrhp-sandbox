---
nrhp_ref: '94000918'
nrhp_refs_all:
- '94000918'
name: Thierwechter House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 305 Fourth Ave. W.
gers_id: eab3177e-3e40-45b0-9b53-3f9294663a9c
status: finished
publishable: true
held_reason: null
lon: -114.31819920000001
lat: 48.1945444
eave_height_m: 4.64
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000918
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: 'Minor: Overture rectangle 12.6x8.6m fits overall envelope (enclosed porch + main
    + lower rear wing), but internal subdivision/cross-gable location are interpreted from photos, not
    footprint notches.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000918.py
model_file: models/montana/flathead/models-by-gers/eab3177e-3e40-45b0-9b53-3f9294663a9c.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31819920000001
  lat: 48.1945444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000008fc2f5285c945cc04fb16a10e6184840e31c75745c945cc02a73f38de818484040bd19355f945cc0543a58ffe718484005a568e55e945cc0a8fc6b79e51848408fc2f5285c945cc04fb16a10e6184840
  bbox:
  - -114.318311
  - 48.194503
  - -114.318125
  - 48.194597
  index_anchor_offset_m: 1.54
---

# 94000918 — Thierwechter House

305 Fourth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `eab3177e-3e40-45b0-9b53-3f9294663a9c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000918.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The 1 1/2-story residence possesses very good integrity except for the glazing in of the front porch
- cross-gabled plan, the Palladian window and the recessed semi-circular arch in the front gable end
- decorative wood shinglework in the gable ends, the corbeled central brick chimney, and the coursed argillite basement
- There is a recessed porch on the northeast corner of the house and a lower rear wing
- windows are four-over-one-light double-hung units on the north elevation, and the eaves are returned

## Footprint mismatch

Minor: Overture rectangle 12.6x8.6m fits overall envelope (enclosed porch + main + lower rear wing), but internal subdivision/cross-gable location are interpreted from photos, not footprint notches.

## Gaps

- Footprint is a plain rectangle; porch/main/rear-wing subdivision and cross-gable position inside it are interpretation of text+photos
- Wall colour not stated in nomination (B/W photos); light weatherboard assumed
- Noncontributing rear garage (photo p.11) not modelled
- Interior/rear-wing window placement partly inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
