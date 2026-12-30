---
nrhp_ref: '96000169'
nrhp_refs_all:
- '96000169'
name: Zion Lutheran Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1015 SW. Eighteenth Ave.
gers_id: ec7161ca-bb5e-4ea2-9deb-b9d851623bc0
status: finished
publishable: true
held_reason: null
lon: -122.69212935294118
lat: 45.519781488235296
eave_height_m: 6.6
total_height_m: 18.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000169
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: merged church+education-hall footprint; distinct roofs approximated within it
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000169.py
model_file: models/oregon/multnomah/models-by-gers/ec7161ca-bb5e-4ea2-9deb-b9d851623bc0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69212935294118
  lat: 45.519781488235296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000056b3733f4cac5ec0ef8cb62a89c246405cd207814bac5ec0f00280be88c24640029b73f04cac5ec02e196c8f83c246409de96f534dac5ec063fe1bc583c24640bae875d54dac5ec0dbf236db81c246407fa2b2614dac5ec03bcd5da681c2464073f4f8bd4dac5ec04162bb7b80c246409edb3aee4aac5ec0ef6998eb7ec246403506425747ac5ec0c44950b28bc2464039a39c1e4aac5ec0b20639398dc246406f884c544aac5ec0e8a969728cc24640aace0fc84aac5ec0ee0a7db08cc24640f23bf2ac49ac5ec04b49c5b590c24640bb9289004cac5ec0c76471ff91c2464067b96c744eac5ec0d84ae82e89c24640082d358c4cac5ec03711a22188c2464056b3733f4cac5ec0ef8cb62a89c24640
  bbox:
  - -122.6922885
  - 45.5194983
  - -122.6918543
  - 45.5200805
  index_anchor_offset_m: 9.2
---

# 96000169 — Zion Lutheran Church

1015 SW. Eighteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ec7161ca-bb5e-4ea2-9deb-b9d851623bc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000169.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged church+education-hall footprint; distinct roofs approximated within it

## Gaps

- Merged church+hall footprint rooted; distinct nave/narthex/hall roofs approximated as prisms inside footprint; independent review reversed chancel S/doors+spire N (was reversed), split single roof into three, slender copper spire+cross
- Render1/2 iteration in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000169 Zion Lutheran Church, Portland — PUBLISHABLE (merged-volume note)**

### Evidence
Substitute Docomomo Oregon/Clio (cache absent, NPS not fetched, NOT photo-reviewed): Belluschi 1950 Willamina rose brick, 38ft high >150ft long, glass-block nave, chancel glass, hipped shingle narthex on thin columns, copper doors, 58ft spire, linked 2-story hall. Footprint 1095m2 = church+hall merged.

### Iterations (render1 viewed, fixed, render2 viewed)
Render1 glass blocks tiny/in a line -> enlarged and re-scattered. Render2 spire, brick nave, glass blocks, copper door/canopy, hall windows read.

### Gaps
Merged church+hall footprint, distinct roofs simplified to one hip/gable volume; spire/door positions inferred; Overture heightM 4.04 contradicted by text 11.6/17.7m.

Script: pipeline/manual/96000169.py; renders render1 / render2. No manifest/progress edits.

### Independent review (render3)
PUBLISHABLE (merged-volume note preserved). Nomination Text+Photos read/viewed. Largest fix: orientation reversed - chancel glass 28x22ft moved north edge->south end east wall, copper doors+colonnade south->north narthex, spire to roof break; single merged hip roof split into nave gable + wide-hipped narthex + parish-hall roof; fat brown cone->slender copper spire on square cupola with cross; glass blocks 10in-scale east nave wall only between chancel and narthex; windowless nave W/S panels removed; hall ribbon windows. Render3 viewed (hall roof shrunk inside footprint, re-rendered).
