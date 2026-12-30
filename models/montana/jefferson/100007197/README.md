---
nrhp_ref: '100007197'
nrhp_refs_all:
- '100007197'
name: Hall Bungalow
state: montana
county: Jefferson
county_slug: jefferson
city: Boulder
address: 500 Lower Valley Rd.
gers_id: 011fe79d-1edc-457e-a769-bbbc407a0521
status: finished
publishable: true
held_reason: null
lon: -111.97302366666666
lat: 46.14709195555556
eave_height_m: 3.5
total_height_m: 5.82
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007197
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Moderate/interpretive: ML polygon 19.0x21.7m is U-shaped opening north with straight
    south edge; photo shows recessed south porch between projecting pavilions. Interpreted straight south
    edge as porch-roof aerial outline, kept wing extents/rear recess, recessed porch 2.8m. Depth may be
    ML-inflated.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100007197.py
model_file: models/montana/jefferson/models-by-gers/011fe79d-1edc-457e-a769-bbbc407a0521.gltf
index: models/montana/jefferson/index.yaml
anchor:
  lon: -111.97302366666666
  lat: 46.14709195555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000000069499146fe5bc05d82f865d5124740115bd5ed47fe5bc045402a6ad512474076960ff747fe5bc0a8188cb6cf12474060353bf743fe5bc0849ecdaacf124740663a2aed43fe5bc0c8a87c19d6124740d146095545fe5bc0b066ae1dd6124740eea4cf5845fe5bc0b75d68aed3124740bea7cd9346fe5bc00b5cc3b1d31247400069499146fe5bc05d82f865d5124740
  bbox:
  - -111.9731424
  - 46.1469625
  - -111.9728959
  - 46.1471593
  index_anchor_offset_m: 7.46
---

# 100007197 — Hall Bungalow

500 Lower Valley Rd., Boulder, Jefferson County, Montana.

Status **finished**. GERS `011fe79d-1edc-457e-a769-bbbc407a0521`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007197.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- distinctive, unpretentious but elegant log residence
- low-pitched roof, wide eaves, and symmetrical façade with recessed front porch
- tongue-and-groove seventeen-foot ceilings, and a massive double river-rock fireplace
- South elevation, view to the north (nomination photo caption)

## Footprint mismatch

Moderate/interpretive: ML polygon 19.0x21.7m is U-shaped opening north with straight south edge; photo shows recessed south porch between projecting pavilions. Interpreted straight south edge as porch-roof aerial outline, kept wing extents/rear recess, recessed porch 2.8m. Depth may be ML-inflated.

## Gaps

- NPS Text and Photos PDFs not digitized (1965-byte PNG placeholder); sculpted from Historic Montana sign text + nomination south-elevation photo hosted there, labeled
- Rear/north courtyard elevations unseen; windows inferred; east wing longer north per ML footprint unverified
- Heights by photo proportion + 17-ft ceiling note; Overture ML height 3.50m treated as eave-like
- Interior double river-rock fireplace not modeled (exterior only); chimney stone rendered pale trim

## Judge / review summary

_No judge/review summary recorded in index.yaml._
