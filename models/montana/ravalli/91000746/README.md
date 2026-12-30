---
nrhp_ref: '91000746'
nrhp_refs_all:
- '91000746'
name: Howe, John G., House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 215 Park Ave.
gers_id: 4f7d4ff9-4f06-4115-9dc8-4904ba612cb7
status: finished
publishable: true
held_reason: null
lon: -114.08572605555554
lat: 46.50744332222222
eave_height_m: 4.97
total_height_m: 7.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000746
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint fits text (main 13.7x9.46m + west addition 2.95x7.83m); porch/core
    split at x=6.2 is photo-proportion interpretation. Contributing garage NW absent from footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000746.py
model_file: models/montana/ravalli/models-by-gers/4f7d4ff9-4f06-4115-9dc8-4904ba612cb7.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08572605555554
  lat: 46.50744332222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000004917f60f7d855cc03b8501f0f44047406c49fdab7d855cc03b8501f0f4404740a2e991ab7d855cc09cad179ef240474037da160a7d855cc09cad179ef240474037da160a7d855cc0d70d805df240474015b1e31a7a855cc06ccd565ef2404740aa70ba1b7a855cc01767672cf54047404917f60f7d855cc083a7902bf54047404917f60f7d855cc03b8501f0f4404740
  bbox:
  - -114.0857954
  - 46.5073964
  - -114.0855777
  - 46.5074821
  index_anchor_offset_m: 3.05
---

# 91000746 — Howe, John G., House

215 Park Ave., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `4f7d4ff9-4f06-4115-9dc8-4904ba612cb7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000746.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1^-story, decorative cast concrete block, hip-roofed foursquare style home
- An open porch extends across the principal (east) facade, which faces Park Avenue
- The opening in the balustrade and the entrance door are slightly south of center
- A cottage window is located at each side of the door
- Hip-roofed dormers with double 1-over-l doublehung windows
- A brick chimney with metal cap is centered at the west end of the roof ridge

## Footprint mismatch

Minor: footprint fits text (main 13.7x9.46m + west addition 2.95x7.83m); porch/core split at x=6.2 is photo-proportion interpretation. Contributing garage NW absent from footprint.

## Gaps

- Contributing garage NW is a separate building not in the matched footprint; not modeled.
- Porch depth (east 1.93m of footprint) and eave/ridge heights by photo proportion; Overture ML 4.97m treated as mean roof height, not eave.
- West addition window/door placement partly inferred; only east/north elevations photographed.
- Dormer cheek geometry simplified; deck rail simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
