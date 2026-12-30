---
nrhp_ref: 08001325
nrhp_refs_all:
- 08001325
name: Olsson, Don E., House and Garage
state: montana
county: Lake
county_slug: lake
city: Ronan
address: 503 4th Ave. SW.
gers_id: d8dca7f5-0c96-4d75-bab9-10cf433d4643
status: finished
publishable: true
held_reason: null
lon: -114.10349154444445
lat: 47.5268834
eave_height_m: 4.38
total_height_m: 6.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001325
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'MAJOR mismatch: Overture L polygon (16.1x16.2m) leg extends SW with NE notch, mirrored
    vs text L (NW wing, east front on 4th Ave); likely merged house/garage/terrace trace or mis-trace
    (medium confidence, provisional). Evidence L sculpted inside footprint bbox: main block east, wing
    west at north.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001325.py
model_file: models/montana/lake/models-by-gers/d8dca7f5-0c96-4d75-bab9-10cf433d4643.gltf
index: models/montana/lake/index.yaml
anchor:
  lon: -114.10349154444445
  lat: 47.5268834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000007806b243a1865cc078d4981073c34740a8734529a1865cc015ab06616ec3474025afce31a0865cc00fa6176b6ec3474037ecad37a0865cc02025766d6fc3474062461dc29d865cc09198a0866fc3474086c0dbcd9d865cc0964fa09971c34740aff7d15f9e865cc08412c19371c3474014330c699e865cc0d105f52d73c347407806b243a1865cc078d4981073c34740
  bbox:
  - -114.1035928
  - 47.526806
  - -114.1033788
  - 47.5269525
  index_anchor_offset_m: 1.33
---

# 08001325 — Olsson, Don E., House and Garage

503 4th Ave. SW., Ronan, Lake County, Montana.

Status **finished**. GERS `d8dca7f5-0c96-4d75-bab9-10cf433d4643`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001325.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular-plan, gabled roof, frame house
- faces east onto 4th Avenue, SW
- addition near the northwest corner formed an L-shaped plan
- ridge parallels 4th Avenue and perpendicular wing roof set at same height as main ridge
- ledge stone chimney stack near the north end
- eaves have a deep fascia slightly canted inward

## Footprint mismatch

MAJOR mismatch: Overture L polygon (16.1x16.2m) leg extends SW with NE notch, mirrored vs text L (NW wing, east front on 4th Ave); likely merged house/garage/terrace trace or mis-trace (medium confidence, provisional). Evidence L sculpted inside footprint bbox: main block east, wing west at north.

## Gaps

- Photos PDF is NPS not-digitized placeholder (p.1 viewed); TEXT-ONLY sculpt from S7 per-elevation description, no building photo seen
- Garage is a separate contributing building ~12ft north - not modeled (matched building = house), flagged
- Heights/dimensions estimated (eave 2.95, ridge 5.35, chimney 6.05; main 8.3x13.0m, wing 7.4x4.8m in footprint bbox); Overture ML 4.38 rejected as eave
- Chartreuse trim/fascia approximated by fixed cream trim material (palette limit)
- Inset entry diagonal cheek and reveal depths simplified to panels/doors

## Judge / review summary

_No judge/review summary recorded in index.yaml._
