---
nrhp_ref: '86000890'
nrhp_refs_all:
- '86000890'
name: Rock Creek State Bank
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Main St.
gers_id: 0c4ae664-4ccf-4a6b-9c3b-c38a4ab064b0
status: finished
publishable: true
held_reason: null
lon: -108.97093216666667
lat: 45.48443983333333
eave_height_m: 5.0
total_height_m: 7.37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000890.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000890.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000890
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is a 28.9x23.6m rectangle (whole block incl. neighbours,
    no canted corner) vs bank ~17x10.5m by photo window spacing (nomination lot 60ft). Model is the bank
    only, long axis aligned to footprint long axis (NE-SW), canted corner at NE end; exact position/orientation
    within the block is inferred and needs re-join.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000890.py
model_file: models/montana/carbon/models-by-gers/0c4ae664-4ccf-4a6b-9c3b-c38a4ab064b0.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.97093216666667
  lat: 45.48443983333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000006000000b7a1180f253e5bc0ec9c0bc803be4640224f37f5263e5bc088951b5602be4640a0be0a95243e5bc0d8a66730fcbd4640f6e8b23d1f3e5bc0595f6e4100be46407879df9d213e5bc0094e226706be4640b7a1180f253e5bc0ec9c0bc803be4640
  bbox:
  - -108.9711278
  - 45.4842587
  - -108.9706568
  - 45.4845704
  index_anchor_offset_m: 4.19
---

# 86000890 — Rock Creek State Bank

Main St., Joliet, Carbon County, Montana.

Status **finished**. GERS `0c4ae664-4ccf-4a6b-9c3b-c38a4ab064b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000890.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- canted wall entrance onto Main Street
- high rock faced sandstone ashlar foundation
- semi-eliptical arched windows with sandstone keystones and sills
- stone water molding extending continuously across the walls at the window levels
- metal cornice is detailed with dentils
- brick parapet capped with a soldier course

## Footprint mismatch

MAJOR: Overture footprint is a 28.9x23.6m rectangle (whole block incl. neighbours, no canted corner) vs bank ~17x10.5m by photo window spacing (nomination lot 60ft). Model is the bank only, long axis aligned to footprint long axis (NE-SW), canted corner at NE end; exact position/orientation within the block is inferred and needs re-join.

## Gaps

- MAJOR footprint mismatch (see footprintMismatch): bank size ~17x10.5m estimated from photo window spacing; exact position/orientation within block inferred
- Semi-elliptical arches approximated with semicircular arch geometry
- South/west fenestration inferred from rear description
- BANK lettering as panel + block marks, no letter geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
