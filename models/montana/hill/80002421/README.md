---
nrhp_ref: '80002421'
nrhp_refs_all:
- '80002421'
name: Young--Almas House
state: montana
county: Hill
county_slug: hill
city: Havre
address: 419 4th Ave.
gers_id: f5c9cca0-e802-48e1-aac2-0b34e249c60f
status: finished
publishable: true
held_reason: null
lon: -109.67701857142858
lat: 48.54961442857143
eave_height_m: 4.31
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002421
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon 24.0x18.1 m vs text overall 45x59 ft (13.7x18.0 m); polygon
    merges the 1978 30x90 ft chapel addition north and/or NE carriage house. Sculpted main house only
    (13.7 deep x 17.4 wide) in west portion, front facade west per photo caption p.2; east part of polygon
    left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002421.py
model_file: models/montana/hill/models-by-gers/f5c9cca0-e802-48e1-aac2-0b34e249c60f.gltf
index: models/montana/hill/index.yaml
anchor:
  lon: -109.67701857142858
  lat: 48.54961442857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000ee79feb4516b5bc03370404b57464840b3614d65516b5bc0060dfd135c4648401b48179b566b5bc0adc1fbaa5c4648405d37a5bc566b5bc0074147ab5a464840c23060c9556b5bc096cd1c925a464840bc5983f7556b5bc068b114c957464840ee79feb4516b5bc03370404b57464840
  bbox:
  - -109.677169
  - 48.549539
  - -109.676843
  - 48.549703
  index_anchor_offset_m: 3.14
---

# 80002421 — Young--Almas House

419 4th Ave., Havre, Hill County, Montana.

Status **finished**. GERS `f5c9cca0-e802-48e1-aac2-0b34e249c60f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002421.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Spanish colonial style residence with a stuccoed exterior and a hipped roof of red terra-cotta tile
- one-story with a single room elevated on the northwest corner
- basic U-shaped design with an interior courtyard, approximately 45' x 59'
- curvilinear parapet ornaments the entry portico, supported by two cement pillars
- three window bay protrudes to the left of the porch and there is a large picture window to the right
- four band windows on each the north, south and west sides

## Footprint mismatch

MAJOR: Overture polygon 24.0x18.1 m vs text overall 45x59 ft (13.7x18.0 m); polygon merges the 1978 30x90 ft chapel addition north and/or NE carriage house. Sculpted main house only (13.7 deep x 17.4 wide) in west portion, front facade west per photo caption p.2; east part of polygon left empty.

## Gaps

- Footprint merges chapel addition/carriage house; main house only modeled in west portion, east polygon empty
- Heights by photo proportion (Overture ML 4.31 m eave-ish only); NW room pyramid/finial estimated
- Courtyard interior and exact U-arm split inferred; axis-aligned vs ~5 deg polygon tilt
- Chapel (1978, detached) and carriage house are contributing/context but not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
