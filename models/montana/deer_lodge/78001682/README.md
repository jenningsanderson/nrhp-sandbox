---
nrhp_ref: '78001682'
nrhp_refs_all:
- '78001682'
name: St. Mark's Episcopal Church
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 601 Main St.
gers_id: bade76bc-bd94-47bf-8f1f-502bc3a14338
status: finished
publishable: true
held_reason: null
lon: -112.95409977777778
lat: 46.12512244444444
eave_height_m: 5.49
total_height_m: 17.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001682
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: 'ML footprint (23.8x16.8m, rotated -9deg) is a simplified envelope: west nave/tower
    block narrower, east transept/apse block full width; decomposition follows that step. Overture ML
    total height 10.74m rejected for bell tower (photo proportion ~17.9m to cross).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001682.py
model_file: models/montana/deer_lodge/models-by-gers/bade76bc-bd94-47bf-8f1f-502bc3a14338.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95409977777778
  lat: 46.12512244444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000f1845e7f123d5cc0282b86ab031047409f9273620f3d5cc04087f9f202104740c83f33880f3d5cc0e1b20a9b01104740b7088cf50d3d5cc0ee60c43e011047409a0986730d3d5cc01b498270051047404c38f4160f3d5cc00f9bc8cc051047401cb4571f0f3d5cc0bc404981051047409d2adf33123d5cc0a4e4d53906104740f1845e7f123d5cc0282b86ab03104740
  bbox:
  - -112.954254
  - 46.125038
  - -112.953946
  - 46.12519
  index_anchor_offset_m: 1.83
---

# 78001682 — St. Mark's Episcopal Church

601 Main St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `bade76bc-bd94-47bf-8f1f-502bc3a14338`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001682.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- square entrance bell tower on the northwest corner
- thick bearing walls of the nave, transepts and bell tower are buttressed
- four windows on the south wall of the nave between the buttresses
- large window in the west gable, divided into three panels with small circular windows above
- steep pyramidal roof, also wood shingled, that caps the bell tower
- small projecting squared turrets with pyramidal roofs of stone slabs

## Footprint mismatch

ML footprint (23.8x16.8m, rotated -9deg) is a simplified envelope: west nave/tower block narrower, east transept/apse block full width; decomposition follows that step. Overture ML total height 10.74m rejected for bell tower (photo proportion ~17.9m to cross).

## Gaps

- Only one nomination photo (west front); north/rear fenestration inferred from S7
- Tower height by photo proportion, not measured
- Brick addition shares stone wall material
- Stained glass color uniform accent

## Judge / review summary

_No judge/review summary recorded in index.yaml._
