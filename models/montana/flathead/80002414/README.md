---
nrhp_ref: '80002414'
nrhp_refs_all:
- '80002414'
name: St. Richard's Church
state: montana
county: Flathead
county_slug: flathead
city: Columbia Falls
address: 505 W. 4th Ave.
gers_id: efd2078c-b697-4fbe-abf9-11550e23f31f
status: finished
publishable: true
held_reason: null
lon: -114.1862826
lat: 48.3739226
eave_height_m: 4.19
total_height_m: 18.29
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002414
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
  footprint_mismatch: Microsoft ML footprint is a perfect axis-aligned 20.26x13.16m rectangle, likely
    a bounding box including projecting tower/chimney rather than true wall outline; nave modeled 17.5x11m
    with projecting tower inside that bbox. Identity not in doubt, exact wall lines are.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002414.py
model_file: models/montana/flathead/models-by-gers/efd2078c-b697-4fbe-abf9-11550e23f31f.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.1862826
  lat: 48.3739226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007c992842ea8b5cc060e5d022db2f48407c992842ea8b5cc03b730f09df2f4840fddb65bfee8b5cc03b730f09df2f4840fddb65bfee8b5cc060e5d022db2f48407c992842ea8b5cc060e5d022db2f4840
  bbox:
  - -114.186447
  - 48.373875
  - -114.186173
  - 48.373994
  index_anchor_offset_m: 2.42
---

# 80002414 — St. Richard's Church

505 W. 4th Ave., Columbia Falls, Flathead County, Montana.

Status **finished**. GERS `efd2078c-b697-4fbe-abf9-11550e23f31f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002414.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, gabled building of gothic design
- It is brick, with wood doors and windows, a cedar shingle roof
- wood and shingle steeple that stands about sixty feet off the ground
- 12'xl2' garage door that was installed, about 1965, in the back wall
- There is a 6'xlO 1 entry in the front
- ceiling is a vaulted gothic arch and is about 28' to the ridge

## Footprint mismatch

Microsoft ML footprint is a perfect axis-aligned 20.26x13.16m rectangle, likely a bounding box including projecting tower/chimney rather than true wall outline; nave modeled 17.5x11m with projecting tower inside that bbox. Identity not in doubt, exact wall lines are.

## Gaps

- Front orientation assumed west from E-W long axis; photo captions give no compass direction — verify against street frontage
- Side window count 4/side inferred (photos show 3 clearly, 4th partly obscured)
- Multi-color stained glass rendered single blue accent; tracery simplified
- Eave/ridge estimated from window/ceiling dimensions and photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
