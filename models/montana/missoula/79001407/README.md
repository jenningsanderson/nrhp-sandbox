---
nrhp_ref: '79001407'
nrhp_refs_all:
- '79001407'
name: Wilma Theatre
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 104 S. Higgins Ave.
gers_id: f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9
status: finished
publishable: true
held_reason: null
lon: -113.99611014285713
lat: 46.86970964285714
eave_height_m: 31.4
total_height_m: 31.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001407
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate: OSM polygon ~61m long x ~25m wide vs nomination 189x67ft (57.6x20.4m)
    - about 4.5m wider than text (walkway/marquee/side additions likely in outline). Sculpted to footprint
    outline with tower u0-26m + theatre u26-60m; front facade therefore wider-spaced than photo. Height
    Overture 31.4m kept.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001407.py
model_file: models/montana/missoula/models-by-gers/f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99611014285713
  lat: 46.86970964285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000075875e90be7f5cc0f9ed354e546f4740074c9649c37f5cc04908fb1b596f474066aabb0dc57f5cc0f88bd992556f4740838f1c44c67f5cc011c07229536f474082830717bc7f5cc0345fca65486f474077c7180eba7f5cc0b93e62aa4f6f474075875e90be7f5cc0f9ed354e546f4740
  bbox:
  - -113.9964762
  - 46.8693969
  - -113.9957309
  - 46.8699069
  index_anchor_offset_m: 4.18
---

# 79001407 — Wilma Theatre

104 S. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001407.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- eight stories tall with a mezzanine and full basement below
- 67 feet wide and 189 feet long of brown brick construction
- front or south elevation is broken into three parts with the central portion consisting of four windows divided by raised pilasters flanked by paired windows at each end
- eighth floor is set off with a banded cornice and the dividing pilasters are accented with terra-cotta panels depicting a grecian urn motif
- topped by a double cornice with brackets decorated with floral pendants and fleur-de-lis
- rear portion of the theatre is also of brick with pilasters that conform to the structure, with coffered panels along the roof line, terminate with a penthouse over the stage area

## Footprint mismatch

Moderate: OSM polygon ~61m long x ~25m wide vs nomination 189x67ft (57.6x20.4m) - about 4.5m wider than text (walkway/marquee/side additions likely in outline). Sculpted to footprint outline with tower u0-26m + theatre u26-60m; front facade therefore wider-spaced than photo. Height Overture 31.4m kept.

## Gaps

- Footprint ~61x25m vs text 189x67ft (57.6x20.4m): ~4.5m wider than nomination, sculpted to footprint outline
- Tower/theatre split at u=26m by photo proportion; east elevation fenestration inferred from west
- Ground floor largely obscured by bridge in p.1; storefronts/marquee arrangement inferred
- Blade sign modeled without lettering; interior photos pp.5+ not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
