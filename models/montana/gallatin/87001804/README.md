---
nrhp_ref: '87001804'
nrhp_refs_all:
- '87001804'
name: Brandenburg House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 122 W. Lamme
gers_id: 9fe72d79-3cfd-4f2c-98b3-06abdb541c43
status: finished
publishable: true
held_reason: null
lon: -111.0396331
lat: 45.6806036
eave_height_m: 9.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001804
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: OSM footprint 13.5x41.7m N-S, class commercial - merged parcel/buildings
    south of house. Model is house only at north end of polygon; southern ~28m left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001804.py
model_file: models/montana/gallatin/models-by-gers/9fe72d79-3cfd-4f2c-98b3-06abdb541c43.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0396495
  lat: 45.68056584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000007e2a5db08ac25bc0069bdfd517d7464037cc86eb87c25bc00096f0df17d74640a93fb10488c25bc09a2fe53224d7464006e055c58ac25bc035f4aa2924d746407e2a5db08ac25bc0069bdfd517d74640
  bbox:
  - -111.0397199
  - 45.6804149
  - -111.0395459
  - 45.6807922
  index_anchor_offset_m: 4.36
---

# 87001804 — Brandenburg House

122 W. Lamme, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `9fe72d79-3cfd-4f2c-98b3-06abdb541c43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001804.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two-story single-family I-House has a T-shaped plan
- one-story cross section lying parallel to N. Grand Street at the rear
- small, square wooden porch has chamfered support posts with decorative knee braces
- small balcony above the porch is accessed by a paneled door with a single light
- one-story, half-hexagonal bay protrudes from the west elevation
- All windows have small wooden pedimented lintels

## Footprint mismatch

MAJOR: OSM footprint 13.5x41.7m N-S, class commercial - merged parcel/buildings south of house. Model is house only at north end of polygon; southern ~28m left empty.

## Gaps

- Photo p.1 obscured by evergreens; facade detail from text, bay/porch proportions estimated
- Color inferred pale cream from B/W photo + shiplap text (no color stated)
- Rear cross-wing width/ell porch arrangement interpreted from T-plan text
- Heights by I-House proportion (eave 6.5, ridge 9.4); manifest class-default 9.0/12.2 rejected
- Scroll-cut balustrade simplified to plain balusters

## Judge / review summary

_No judge/review summary recorded in index.yaml._
