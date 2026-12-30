---
nrhp_ref: '87001802'
nrhp_refs_all:
- '87001802'
name: Gifford House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 112 S. Grand
gers_id: 8039bd39-e079-47f9-8552-f9b5a227238f
status: finished
publishable: true
held_reason: null
lon: -111.03976390000001
lat: 45.678054442857146
eave_height_m: 7.05
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001802
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: GERS footprint 25.5x29.3m (subtype religious) merges house with adjacent
    Grand Avenue Christian Church visible at photo left; house sculpted at evidence size (~8.4x10m + wrap
    porch) in SE portion, church omitted. Join needs split.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001802.py
model_file: models/montana/gallatin/models-by-gers/8039bd39-e079-47f9-8552-f9b5a227238f.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03976390000001
  lat: 45.678054442857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000070000001168fa368ec25bc0e4da5031ced646406a6b44308ec25bc089aeb085c5d64640f63581d888c25bc0c56a3d8dc5d646404934dcdb88c25bc09f82b2dfc9d64640b3fb9f0d8ac25bc0750305dec9d6464007fafa108ac25bc0f6173037ced646401168fa368ec25bc0e4da5031ced64640
  bbox:
  - -111.0399301
  - 45.6779029
  - -111.0396024
  - 45.6781682
  index_anchor_offset_m: 3.67
---

# 87001802 — Gifford House

112 S. Grand, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `8039bd39-e079-47f9-8552-f9b5a227238f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001802.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, single-family residence has an irregular plan with a wrap-around hip-roofed porch across the front
- porch features a spindle railing, turned wood posts
- central cottage window fixed with an elaborate stained glass transom
- beveled siding on the first floor, shingles on the second floor (flared out at second floor line)
- vertical wainscoting in the gable ends with 1 x 4 lattice covering
- axis of the roof is perpendicular to the street. There is a central brick chimney

## Footprint mismatch

MAJOR: GERS footprint 25.5x29.3m (subtype religious) merges house with adjacent Grand Avenue Christian Church visible at photo left; house sculpted at evidence size (~8.4x10m + wrap porch) in SE portion, church omitted. Join needs split.

## Gaps

- Church merged in footprint not modeled; house placement in SE polygon portion inferred from photo/address
- Side/rear fenestration inferred (single front photo)
- Overture heights are merged-church values, overridden by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
