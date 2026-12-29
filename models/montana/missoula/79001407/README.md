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
lon: -113.996105
lat: 46.869672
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
