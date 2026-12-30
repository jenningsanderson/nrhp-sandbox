---
nrhp_ref: '79001426'
nrhp_refs_all:
- '79001426'
name: U. S. Post Office
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 400 N. Main St
gers_id: a1bb3a4f-5d9c-4ca0-b4d6-74b3cf0d828a
status: finished
publishable: true
held_reason: null
lon: -112.53879807619047
lat: 46.014690933333334
eave_height_m: 6.5
total_height_m: 18.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001426
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR-ish: Overture polygon (named ''Butte - Silver Bow Courthouse'') is ~42.5m
    west edge x ~57m deep, irregular 20-point outline, larger than nominated 37.1x48.0m building, apparently
    merged with adjoining courthouse mass. Evidence-form building centered on polygon centroid, facade
    axis from polygon west edge facing WNW; polygon not filled. Join/footprint needs coordinator review.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001426.py
model_file: models/montana/silver_bow/models-by-gers/a1bb3a4f-5d9c-4ca0-b4d6-74b3cf0d828a.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.53879807619047
  lat: 46.014690933333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000150000001ddce74276225cc0f0ae6994e40147408e7d248076225cc0effe1df6e70147408ccdd8e179225cc060baff7ee70147401b9fc9fe79225cc0f4739e0ce9014740486de2e47e225cc0304ad05fe8014740a15923cc7e225cc07e778604e7014740c368b16f82225cc060788082e601474005ce082582225cc0f701486de2014740530f2ca281225cc0c278bc7fe2014740e256e65281225cc0f99d2633de014740ed180dcf81225cc059a65f22de014740d05e228381225cc04f3860fcd90147409c12b5d97d225cc001f73c7fda014740786ae4a97d225cc025b9b2fad9014740a4fb390579225cc09ce9149ada0147405114e81379225cc0073eab71db0147405351065875225cc08f7ddaf2db0147406beff89b75225cc0e15520c4df0147401df3f05476225cc070e2f5aadf01474094c72eac76225cc00ef62686e40147401ddce74276225cc0f0ae6994e4014740
  bbox:
  - -112.5392112
  - 46.0144647
  - -112.5384121
  - 46.0149246
  index_anchor_offset_m: 1.79
---

# 79001426 — U. S. Post Office

400 N. Main St, Butte, Silver Bow County, Montana.

Status **finished**. GERS `a1bb3a4f-5d9c-4ca0-b4d6-74b3cf0d828a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001426.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Originally a U-shaped, three storey building
- overall dimensions were 121' 8" X 82'
- Measuring 121' 8" X 157' 7 1/2" overall, the northeast corner is indented 29' 4" X 30' 11"
- light court
- bounded at the roof elevation by a parapeted balustrade
- The roof is flat and is composition over concrete

## Footprint mismatch

MAJOR-ish: Overture polygon (named 'Butte - Silver Bow Courthouse') is ~42.5m west edge x ~57m deep, irregular 20-point outline, larger than nominated 37.1x48.0m building, apparently merged with adjoining courthouse mass. Evidence-form building centered on polygon centroid, facade axis from polygon west edge facing WNW; polygon not filled. Join/footprint needs coordinator review.

## Gaps

- Basement exposure averaged 1.6m; text says it varies with slope, flat grade modeled
- Light-court position centered; text gives size not offsets; court window placement inferred
- Eagle relief/cartouche abstracted; inscription omitted
- Manifest 6.5m area-default rejected for text storey dimensions

## Judge / review summary

_No judge/review summary recorded in index.yaml._
