---
nrhp_ref: '85003037'
nrhp_refs_all:
- '85003037'
name: Imperial Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 422--426 S.W. Broadway
gers_id: dd2e003c-a776-43d0-9d68-c7fe33dba0db
status: finished
publishable: true
held_reason: null
lon: -122.67851608333335
lat: 45.520810133333335
eave_height_m: 21.65
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003037
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85003037.py
model_file: models/oregon/multnomah/models-by-gers/dd2e003c-a776-43d0-9d68-c7fe33dba0db.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67851608333335
  lat: 45.520810133333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b53dd57c70ab5ec010577325a7c24640ff04172b6aab5ec000cadfbda3c24640e3c62de667ab5ec0ae6aa400acc2464028507a956bab5ec095acd4fdadc2464098ffeb376eab5ec053b70e69afc24640b53dd57c70ab5ec010577325a7c24640
  bbox:
  - -122.6787407
  - 45.520622
  - -122.6782165
  - 45.5209781
  index_anchor_offset_m: 3.13
---

# 85003037 — Imperial Hotel

422--426 S.W. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `dd2e003c-a776-43d0-9d68-c7fe33dba0db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 48.0/7 floors rejected as incompatible with 6-story text+photos; heights estimated from story count (labelled)
- Terra-cotta ornament/pellet moulding simplified to trim bands+pavilion pilasters; altered storefronts shown as generic bays

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003037 Imperial Hotel — REVIEW**

Status: **publishable**
Evidence: Cache Text+Photos read/viewed. 1894 6-story Richardsonian Romanesque, blue-sandstone base, red brick, corner pavilions, semicircular 5th/attic tiers, cornice+parapet projections, fire escapes S/W.
Iteration: Render1 wrong (N/E) aspect, sparse bays, pale stone; AZ to S facade, 9 bays S/W, darkened stone. Render2 vs S/W photos: reads as stone-base red-brick hotel block.
Gaps: Overture heightM 48 rejected vs 6-story text (labelled estimate); terra-cotta ornament simplified.
Script: `pipeline/manual/85003037.py` · Renders: render1/render2

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **publishable**
Evidence: cache Text read, Photos viewed, render2/script/REVIEW/metadata inspected; render3 viewed after fix.
Largest discrepancy: Stone base was full-width through 2nd floor and S/W bays sparse single windows; text/photos: stone 1st floor only, carried to 3rd sills only at corner pavilions, pavilion(3)+A-B-B-B-A paired+pavilion(3) rhythm.
Fix (iteration 3): Brick from 2nd floor, stone pavilion strips at S/W ends to 7.4m, 14-opening rows floors 2-5+attic on S/W. Render3 viewed: pavilions+brick centre+denser arched tiers read vs S/W photos. Footprint 32x30m vs 100x100ft text OK; Overture 48m height rejection stands.
Renders: render1/render2/render3 · Metadata iterations=3, independentReview recorded.
