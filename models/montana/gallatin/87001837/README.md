---
nrhp_ref: '87001837'
nrhp_refs_all:
- '87001837'
name: Story Motor Company
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 202 W. Main
gers_id: 10057456-121e-44f0-9142-85dc0c2556eb
status: finished
publishable: true
held_reason: null
lon: -111.0403687
lat: 45.67902687142857
eave_height_m: 11.3
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001837.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001837.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001837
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001837.py
model_file: models/montana/gallatin/models-by-gers/10057456-121e-44f0-9142-85dc0c2556eb.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0403687
  lat: 45.67902687142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000ae16331d95c25bc0e2ac889ae8d64640d92b877192c25bc0a1eb0c9de8d646402c2ae27492c25bc0d35cb8bdeed64640a05fa5cc97c25bc056dfafb8eed646404d614ac997c25bc08fae2d97e8d646400cba731797c25bc0246e0498e8d64640ae16331d95c25bc0e2ac889ae8d64640
  bbox:
  - -111.0405151
  - 45.6789731
  - -111.0401882
  - 45.6791608
  index_anchor_offset_m: 4.63
---

# 87001837 — Story Motor Company

202 W. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `10057456-121e-44f0-9142-85dc0c2556eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001837.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This large, one-story building is an excellent example of early 20th century automobile showroom architecture
- remodeled with the present shaped parapet, segmented arched showroom windows and stucco walls by 1927
- large rectangular brick building that occupies the eastern third of the block
- The central portion of the eastern elevation is a full two stories in height and features nine-over-nine, wood frame, double hung windows
- an open garage with a steel truss roof was built between the original front portion of the building and this two-story section prior to 1927
- The present four-bay facade features a decorative stepped parapet and four arched window openings

## Gaps

- MISMATCH FLAGGED: footprint 25.4x20.7m / 528m2 / height 11.3m, named 'First Interstate Bank' in Overture, NRHP point 49.1m from footprint (address inside). Text building extends back nearly a full block: footprint appears to cover only the front portion (or merged modern massing). Historic sections (showroom, garage, 2-story, rear) compressed into footprint depth; proportions south of showroom are inferred, not surveyed.
- Text 'large, one-story' vs 'central portion full two stories': modeled as photographed - one tall showroom story front, two-story section behind/east. Photo-synthesis story disagreement resolved that way.
- Single wall material: stucco cream used throughout; brick rear/2-story sections recorded here, not color-split. West wing fenestration from single distant photo, counts inferred.
- Vertical sign blade modeled from 1987 photo (Firestone) as recognition feature, lettering not modeled; Overture 11.3m height rejected for building mass.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
