---
nrhp_ref: '100000916'
nrhp_refs_all:
- '100000916'
name: Pelton, Charles and Gladys, House
state: montana
county: Stillwater
county_slug: stillwater
city: Fishtail
address: 303 W. Rosebud Rd.
gers_id: 556aac8b-87c8-458e-b703-bf75a65aac5e
status: finished
publishable: true
held_reason: null
lon: -109.52444402
lat: 45.407885480000004
eave_height_m: 4.89
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000916
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: ML footprint is a rotated diamond square (11.3m side); text cardinals mapped to
    its faces (facade SW, north NW, south SE, east NE). Porch/main/rear-porch split inside the ML square
    is interpretation; rear deck/stair extends slightly beyond it. ML square may overstate true foursquare
    width.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100000916.py
model_file: models/montana/stillwater/models-by-gers/556aac8b-87c8-458e-b703-bf75a65aac5e.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.52444402
  lat: 45.407885480000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000081ef91288f615bc0565f025c35b446405753a3a190615bc0314f9dfd37b44640fca5457d92615bc03ed57cf035b446402742340491615bc063e5e14e33b4464081ef91288f615bc0565f025c35b44640
  bbox:
  - -109.524566
  - 45.4078158
  - -109.5243627
  - 45.4079587
  index_anchor_offset_m: 1.6
---

# 100000916 — Pelton, Charles and Gladys, House

303 W. Rosebud Rd., Fishtail, Stillwater County, Montana.

Status **finished**. GERS `556aac8b-87c8-458e-b703-bf75a65aac5e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000916.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- low pyramidal hipped roof with extended eaves
- full width front porch
- Two wide concrete belt courses wrap around the sides of the house
- Flared posts (painted white) are positioned on the rail with two on either side of the centered steps
- central entrance flanked on each side by paired windows
- A massive cobblestone wall chimney dominates the north elevation

## Footprint mismatch

ML footprint is a rotated diamond square (11.3m side); text cardinals mapped to its faces (facade SW, north NW, south SE, east NE). Porch/main/rear-porch split inside the ML square is interpretation; rear deck/stair extends slightly beyond it. ML square may overstate true foursquare width.

## Gaps

- Separate Photos PDF absent (fetch returned 1,965B PNG placeholder, removed); photos viewed embedded in nomination Text PDF pp.30-37.
- ML height 4.89m rejected as eave: two stories, belt courses at 22in and ~10ft above, and photos give eave ~6.7m, ridge 8.9m, chimney cap 10.35m (total includes chimney).
- Cobblestone colour/size variation approximated by stone texture; flared posts approximated; deck stair has no railing geometry.
- Basement windows, coal chutes and clean-out door details omitted/simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
