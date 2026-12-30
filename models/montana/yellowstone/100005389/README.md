---
nrhp_ref: '100005389'
nrhp_refs_all:
- '100005389'
name: Kate Fratt Memorial Parochial School
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 205 North 32nd St.
gers_id: 1e6fdf63-89fb-43a9-b4d9-8b34d2e4c5eb
status: finished
publishable: true
held_reason: null
lon: -108.51153736
lat: 45.78123257
eave_height_m: 6.82
total_height_m: 18.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005389
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Good fit: Overture/OSM polygon used as-is - main block 25.6x25.5m, west principal
    facade facing N 32nd St, rear east wing 9.2x13.6m. Height mismatch only (see gaps).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005389.py
model_file: models/montana/yellowstone/models-by-gers/1e6fdf63-89fb-43a9-b4d9-8b34d2e4c5eb.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.51153736
  lat: 45.78123257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000a0000000b0852cebc205bc09415c3d501e44640d54d1883bd205bc0645ddc4603e44640679f22e2c1205bc07231ab1cffe3464021dfef61c0205bc0d878550cfce34640aa8317d8be205bc04bcadde7f8e346408f7c1464ba205bc09c2c5a25fde34640d023eb15bb205bc05a379490fee34640d1121a77b9205bc030b2ae1b00e446404da1f31abb205bc05d86ff7403e446400b0852cebc205bc09415c3d501e44640
  bbox:
  - -108.5118337
  - 45.7810335
  - -108.5113199
  - 45.7813555
  index_anchor_offset_m: 7.04
---

# 100005389 — Kate Fratt Memorial Parochial School

205 North 32nd St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `1e6fdf63-89fb-43a9-b4d9-8b34d2e4c5eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005389.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- designed the entirely fire proof school in blond iron spot brick (Historic Montana)
- Italian Renaissance Revival details include a low-pitched, hipped, tile roof; deep, overhanging eaves; and decorative concrete brackets (Historic Montana)
- The Collegiate Gothic entrance, with its steep gable roof and concrete pinnacle (Historic Montana)
- stately three-story blonde brick building; Thirteen-foot high ceilings (Yellowstone Valley Woman condo rehab)
- Photo: central gabled entrance bay, arched door up steps, great window above, 3 large windows each side per floor plus narrow flankers

## Footprint mismatch

Good fit: Overture/OSM polygon used as-is - main block 25.6x25.5m, west principal facade facing N 32nd St, rear east wing 9.2x13.6m. Height mismatch only (see gaps).

## Gaps

- NPS Text and Photos PDFs both not digitized (1965-byte placeholder PNG); sculpted from Historic Montana entry + Wikimedia west-facade photo, NOT nomination Section 7
- Carved name panel lettering omitted by rule: blank stone panel
- Rear east wing fenestration/roof inferred (unseen in west photo); side windows regular school pattern inferred
- Overture ML height 6.82m rejected: 3 stories with 13-ft ceilings => eave 13.2m by proportion; pinnacle total 18.35m estimated
- Address discrepancy: NRHP 205 N 32nd St vs Historic Montana/condos 235 N 32nd St - same building, flagged

## Judge / review summary

_No judge/review summary recorded in index.yaml._
