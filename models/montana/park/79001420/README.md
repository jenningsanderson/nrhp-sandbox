---
nrhp_ref: '79001420'
nrhp_refs_all:
- '79001420'
name: Urbach Cabin
state: montana
county: Park
county_slug: park
city: Livingston
address: 9th St. Island
gers_id: 1349eb8c-1ff2-4a8a-966f-6e05a39e82fd
status: finished
publishable: true
held_reason: null
lon: -110.562828
lat: 45.646792
eave_height_m: 3.7
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001420
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/Esri footprint is 4.9x21.8m with long axis NNW-SSE - width matches
    16ft cabin but length is ~3x the 24ft (7.3m) evidence form and axis conflicts captioned NW front (long
    axis NE-SW). Sculpted evidence form 7.3x4.9m + rear addition centered on centroid; manifest match
    low-confidence/provisional, identity/siting needs field/OSM check.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001420.py
model_file: models/montana/park/models-by-gers/1349eb8c-1ff2-4a8a-966f-6e05a39e82fd.gltf
index: models/montana/park/index.yaml
---

# 79001420 — Urbach Cabin

9th St. Island, Livingston, Park County, Montana.

Status **finished**. GERS `1349eb8c-1ff2-4a8a-966f-6e05a39e82fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001420.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- log structure built of hand-hewn timbers laid horizontally and chinked with cement
- rectangular building (about 16' x 24')
- simple gable roof out of which projects a single, central brick chimney
- central door (on the long side of the house) and four-over-four sash windows on either side of the door
- low foundation is of undressed fieldstone
- At the back is a 1-story addition, covered in tar-paper

## Footprint mismatch

MAJOR: Overture/Esri footprint is 4.9x21.8m with long axis NNW-SSE - width matches 16ft cabin but length is ~3x the 24ft (7.3m) evidence form and axis conflicts captioned NW front (long axis NE-SW). Sculpted evidence form 7.3x4.9m + rear addition centered on centroid; manifest match low-confidence/provisional, identity/siting needs field/OSM check.

## Gaps

- Footprint length/orientation conflict (see footprintMismatch); model centered on footprint centroid, true siting within polygon unknown
- SW gable window/loft light inferred from NE side photo
- Rear addition exact size/door position inferred; tar-paper color darkened accent
- Log texture is clapboard-line material plus chinking geometry strips, not individual hand-hewn timbers

## Judge / review summary

_No judge/review summary recorded in index.yaml._
