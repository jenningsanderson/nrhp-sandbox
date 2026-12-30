---
nrhp_ref: '95001580'
nrhp_refs_all:
- '95001580'
name: Two Medicine Campground Camptender's Cabin
state: montana
county: Glacier
county_slug: glacier
city: East Glacier
address: Two Medicine Lake, Glacier NP
gers_id: a27149ca-c0c8-434b-8cb3-e41d9ef192ec
status: finished
publishable: true
held_reason: null
lon: -113.36614248000001
lat: 48.4882581
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001580
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Rotated-square Overture footprint followed; 74m2 is large for camptender cabin but
    consistent with square plan in text.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/95001580.py
model_file: models/montana/glacier/models-by-gers/a27149ca-c0c8-434b-8cb3-e41d9ef192ec.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.36614248000001
  lat: 48.4882581
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a97bae0070575cc03cbf28417f3e484045a56cec6d575cc05bde0b827d3e4840d462f0306d575cc06c43c5387f3e484003999d456f575cc04d24e2f7803e4840a97bae0070575cc03cbf28417f3e4840
  bbox:
  - -113.3662111
  - 48.4882052
  - -113.3660395
  - 48.4883108
  index_anchor_offset_m: 17.9
---

# 95001580 — Two Medicine Campground Camptender's Cabin

Two Medicine Lake, Glacier NP, East Glacier, Glacier County, Montana.

Status **finished**. GERS `a27149ca-c0c8-434b-8cb3-e41d9ef192ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001580.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Rotated-square Overture footprint followed; 74m2 is large for camptender cabin but consistent with square plan in text.

## Gaps

- No Overture height; eave/ridge photo proportion
- Front compass: text says south, footprint edge faces SW - building rotated, flagged
- Log truss simplified to posts+beam+king post; saddle-notch log ends not modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95001580 Two Medicine Camptender's Cabin — manual review**

Photo viewpoint compared: View to NE (front) / view to SW (rear). Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/95001580-Text.pdf, 95001580-Photos.pdf).

Iterations: Render1: wrong azimuth, hip-like builder roof. Render2: custom front-gable on rotated square, chink bands, log posts/truss. Render3: same form, front azimuth.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: No Overture height; front compass south (text) vs SW footprint edge; truss simplified.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7 (square log cabin, front gable ~2ft extension on log columns/truss, door + one west awning window front, west window, rear door, no east features), viewed front/rear photos vs render2. Largest: front had extra window, only 2 columns, chinking bands too white/thick, ridge too shallow, stove pipe too thick. Fixed: door+1 window, four log columns, thinner chink, ridge 5.9m, thin pipe; openings quad fix. Render3 viewed: front gable, 4 posts, door/window match photo1. Remaining: footprint 74m2 large for cabin (followed), front compass SW vs text south, truss simplified.
