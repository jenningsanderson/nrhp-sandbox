---
nrhp_ref: '91001575'
nrhp_refs_all:
- '91001575'
name: Elsinore Theater
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 170 High St. SE.
gers_id: 26832b7e-2137-4c57-89da-779287863dcd
status: finished
publishable: true
held_reason: null
lon: -123.03697449999999
lat: 44.938863455555556
eave_height_m: 13.2
total_height_m: 19.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001575
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium.
    Fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91001575.py
model_file: models/oregon/marion/models-by-gers/26832b7e-2137-4c57-89da-779287863dcd.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03697449999999
  lat: 44.938863455555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000076f59cf5ac25ec016bb229d26784640a958eb7a58c25ec0e21236f22f784640ee6b6e965cc25ec0c95466ef31784640a1866f615dc25ec0c42dd5bb2e78464041953f845dc25ec05ff29ab22e7846403ec5162763c25ec0e10cfe7e31784640672783a364c25ec05bcb097f2b78464088f94dbc5ec25ec098c1189128784640076f59cf5ac25ec016bb229d26784640
  bbox:
  - -123.0373925
  - 44.9386784
  - -123.0366504
  - 44.9390239
  index_anchor_offset_m: 4.68
---

# 91001575 — Elsinore Theater

170 High St. SE., Salem, Marion County, Oregon.

Status **finished**. GERS `26832b7e-2137-4c57-89da-779287863dcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001575.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium. Fit good.

## Gaps

- Trefoil/art-glass detail simplified to arched panels; vertical sign removed in 1962 storm not modelled; depth composed within footprint

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001575 Elsinore Theater — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: 26832b7e-2137-4c57-89da-779287863dcd · Salem, Marion County · 170 High St. SE.
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/91001575-Text.pdf` / `91001575-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001575.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001575.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/91001575
Script: `pipeline/manual/91001575.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/26832b7e-2137-4c57-89da-779287863dcd/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: Tudor Gothic stucco, flat roof, central 4-story parapeted tower, 2.5-story side towers, 2-story corners, Tudor arch recess 3+3 trefoil windows, side/corner Gothic windows, marquee, 3 double doors
- Photos viewed: west front tower composition, arched windows, ELSINORE marquee, stepped parapets

Footprint fit: Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium. Fit good.
Match: confidence high, distance 0.9m, area 1331m2, evidence ['NRHP point 0.9 m from footprint', 'exact Overture address inside/on footprint', 'name similarity 1.00'].

Iterations (2):
Render1 tower front vs west photo, marquee small. Render2 marquee enlarged + belt courses.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Trefoil/art-glass detail simplified to arched panels; vertical sign removed in 1962 storm not modelled; depth composed within footprint

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: thin marquee and flat tower shoulders vs stepped Tudor parapets + deep sign marquee in west photos. Fix: stepped parapet shoulders flanking central tower, taller trim marquee fascia with accent sign band, side-tower belt courses. Render3 viewed. Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
