---
nrhp_ref: '100005396'
nrhp_refs_all:
- '100005396'
name: Howard Lepper Memorial Hall
state: montana
county: Petroleum
county_slug: petroleum
city: Flatwillow
address: Just west of Flatwillow Rd.
gers_id: 4db8229f-9d76-478f-96b8-64fa986d5645
status: finished
publishable: true
held_reason: null
lon: -108.40037804444445
lat: 46.833099144444446
eave_height_m: 5.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005396.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005396.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005396
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM footprint 11.3x22.9m + west entry bump 4.0x5.0m used as-is and matches
    facade photo proportions; provisional match identity is the risk, not footprint shape.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005396.py
model_file: models/montana/petroleum/models-by-gers/4db8229f-9d76-478f-96b8-64fa986d5645.gltf
index: models/montana/petroleum/index.yaml
anchor:
  lon: -108.40037804444445
  lat: 46.833099144444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000068a730009e195bc07f6dfdf49f6a4740bba58b039e195bc0b7c9f2bfa66a474072bf4351a0195bc08d4a45bea66a474013a00150a0195bc0c4978922a46a47403c612e4ea1195bc09a18dc20a46a4740a8a1574da1195bc08f1436a8a26a4740b4aed172a0195bc024d40ca9a26a4740558f8f71a0195bc0c02e79f29f6a474068a730009e195bc07f6dfdf49f6a4740
  bbox:
  - -108.4004703
  - 46.8330062
  - -108.4002686
  - 46.8332138
  index_anchor_offset_m: 1.5
---

# 100005396 — Howard Lepper Memorial Hall

Just west of Flatwillow Rd., Flatwillow, Petroleum County, Montana.

Status **finished**. GERS `4db8229f-9d76-478f-96b8-64fa986d5645`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005396.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rebuilt “bigger and better”
- stage was centered on the wide side of the building
- Craftsman-style hall featured exterior stucco walls and an interior tin ceiling
- View of facade (nomination photo caption)

## Footprint mismatch

Minor: OSM footprint 11.3x22.9m + west entry bump 4.0x5.0m used as-is and matches facade photo proportions; provisional match identity is the risk, not footprint shape.

## Gaps

- NPS Text and Photos PDFs not digitized (1965-byte PNG placeholder); sculpted from Historic Montana sign text + nomination facade/dusk photos, labeled
- Manifest match confidence low/provisional - identity flagged, though west entry bump + proportions corroborate footprint
- East (stage) and end elevations unseen; windows inferred; no chimney modeled (none visible in facade photos)
- Sign board modeled as dark band, lettering not modeled; sash subdivision simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
