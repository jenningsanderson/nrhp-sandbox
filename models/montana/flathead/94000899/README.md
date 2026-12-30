---
nrhp_ref: '94000899'
nrhp_refs_all:
- '94000899'
- '94000886'
name: Kerr House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 136 Fifth Ave. W.
gers_id: 44556bbd-9f5d-41d2-b32e-b503a93ce15a
status: finished
publishable: true
held_reason: null
lon: -114.32062166
lat: 48.19482476
eave_height_m: 5.84
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000899
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 18.0x11.2m fits house incl. front/rear porches; front = west short edge
    (Fifth Ave W). Contributing garage at rear of lot is outside matched footprint and not modeled.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000899.py
model_file: models/montana/flathead/models-by-gers/44556bbd-9f5d-41d2-b32e-b503a93ce15a.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32062166
  lat: 48.19482476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c187b77386945cc03f13ab50ee1848406a7c708882945cc0eb56cf49ef184840a5c233fc82945cc09075278ef2184840fccd7ae786945cc0b4ad669df1184840c187b77386945cc03f13ab50ee184840
  bbox:
  - -114.3207339
  - 48.1947728
  - -114.3204671
  - 48.1949022
  index_anchor_offset_m: 2.15
---

# 94000899 — Kerr House

136 Fifth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `44556bbd-9f5d-41d2-b32e-b503a93ce15a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000899.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- transitional Colonial Revival brick residence
- cross-gabled house has an integrated full-width front porch with Tuscan columns resting on brick piers that extend to the ground
- windows are single, paired and triple wooden one-over-one-light double-hung units
- gable ends have decorative shingle work
- decorative row of angled bricks along the top of the relieving arches of the firstfloor windows
- engaged rear porch is original

## Footprint mismatch

Footprint 18.0x11.2m fits house incl. front/rear porches; front = west short edge (Fifth Ave W). Contributing garage at rear of lot is outside matched footprint and not modeled.

## Gaps

- Contributing rear garage (photo p.9) not modeled — matched building is the house
- Cross-gable south end window dark-on-dark in render; geometry present, low contrast
- North side fenestration inferred from south
- Eave 4.3m by photo proportion; ML height 5.84m matches neither eave nor peak

## Judge / review summary

_No judge/review summary recorded in index.yaml._
