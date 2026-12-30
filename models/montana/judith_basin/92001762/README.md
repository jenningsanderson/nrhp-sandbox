---
nrhp_ref: '92001762'
nrhp_refs_all:
- '92001762'
name: Wood Lawn Farm
state: montana
county: Judith Basin
county_slug: judith_basin
city: Hobson
address: 5 mi. W of Hobson on Utica Rd. No. 239
gers_id: 71eac908-188b-40c2-b514-adacbe52f1a0
status: finished
publishable: true
held_reason: null
lon: -109.97624685999999
lat: 46.98966876
eave_height_m: 5.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001762
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: ML footprint (low-confidence, provisional) is a simplified ~13.0x6.7m rectangle
    = main block only; veranda (E+S), enclosed N/S porches and south bay project beyond it. Farm complex
    outbuildings are separate contributing buildings not in this footprint.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001762.py
model_file: models/montana/judith_basin/models-by-gers/71eac908-188b-40c2-b514-adacbe52f1a0.gltf
index: models/montana/judith_basin/index.yaml
anchor:
  lon: -109.97624685999999
  lat: 46.98966876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b5fe96007c7e5bc05a1e5a1aae7e47402c3295d97b7e5bc072dc291dac7e474092d56311797e5bc0cb69aa82ac7e47401ba26538797e5bc0b3abda7fae7e4740b5fe96007c7e5bc05a1e5a1aae7e4740
  bbox:
  - -109.9763185
  - 46.9896275
  - -109.9761394
  - 46.9897003
  index_anchor_offset_m: 1.46
---

# 92001762 — Wood Lawn Farm

5 mi. W of Hobson on Utica Rd. No. 239, Hobson, Judith Basin County, Montana.

Status **finished**. GERS `71eac908-188b-40c2-b514-adacbe52f1a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001762.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The full attic of this residence is located within the gable space. Lighted by two round-headed windows on the east and north sides
- the chimneys are angled to merge at the ridges of the gable roofs
- the major alterations are porch enclosures and the bay roof alteration
- cross gables with the window centered in the gable, an off-center main door, a balustrade porch, the brick interior chimneys
- The turret, which is characteristic of the Queen Anne architectural style, was removed in the 1940s
- Replacement of the transardic roof of the bay with an open gable

## Footprint mismatch

ML footprint (low-confidence, provisional) is a simplified ~13.0x6.7m rectangle = main block only; veranda (E+S), enclosed N/S porches and south bay project beyond it. Farm complex outbuildings are separate contributing buildings not in this footprint.

## Gaps

- Section 7 pp.1-2 absent from cached OCR text (starts p.3); exterior description reconstructed from S7 pp.3-5, S8 architectural significance, and Photos pp.1,3,5
- Heights by photo proportion (eave 6.1, ridge 9.0) overriding manifest area-default 5.0/6.68; no dimensioned height in text
- South bay form/placement interpreted: 2nd-floor bay room + open-gable replacement roof per S8; bay sits inside veranda line
- Contributing outbuildings (barn 81x46ft, cattle shed, shop, hog/ice/chicken houses, garage) not modeled - residence only
- Turret removed in 1940s and original mansard bay roof not modeled (current form modeled)
- Unseen west/rear fenestration regularized from text room layout

## Judge / review summary

_No judge/review summary recorded in index.yaml._
