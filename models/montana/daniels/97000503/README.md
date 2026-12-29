---
nrhp_ref: '97000503'
nrhp_refs_all:
- '97000503'
name: Daniels, Mansfield A., House
state: montana
county: Daniels
county_slug: daniels
city: Scobey
address: Approximately 2 mi. W of MT 13 and 2 mi. SW of Scobey
gers_id: 9e5f2a06-0c8b-49ba-9e7f-0635b1a2bcd5
status: finished
publishable: true
held_reason: null
lon: -105.4650081
lat: 48.7730938
eave_height_m: 4.31
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000503
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000503.py
model_file: models/montana/daniels/models-by-gers/9e5f2a06-0c8b-49ba-9e7f-0635b1a2bcd5.gltf
index: models/montana/daniels/index.yaml
---

# 97000503 — Daniels, Mansfield A., House

Approximately 2 mi. W of MT 13 and 2 mi. SW of Scobey, Scobey, Daniels County, Montana.

Status **finished**. GERS `9e5f2a06-0c8b-49ba-9e7f-0635b1a2bcd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Daniels Residence is a 2.5 story Craftsman style home of frame construction
- square main block with a cross gabled roof, and a projecting rear wing
- clad with narrow gauge lap siding; wooden shingling trimmed the front gable
- stands on a coursed stone foundation
- On the east elevation, the symmetrical design of the facade is dominated by the rooflines of projecting porches and the main gable
- main entrance is placed centrally on the first floor, directly above it a second floor doorway opens onto a balcony

## Gaps

- Footprint is Microsoft ML only (no OSM), a plain rotated rectangle; porch/balcony/wing breaks placed from text+photos within it, flagged. Text cardinal directions vs NE-SW rotation: front modeled at NE end.
- ML height 4.31 m rejected; heights inferred. Siding now steel/light per text+photos (original color unknown, B/W photos); dark shingled gables from photos.
- Replacement casements in photos vs original fixed/transomed units in text: modeled closer to original fenestration pattern, labeled.
- Turned spindles, leaded diamond transoms, battered column taper simplified; rear porch enclosure shown as glazed shed porch.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
