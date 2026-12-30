---
nrhp_ref: '93000917'
nrhp_refs_all:
- '93000917'
name: Long, A. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1987 SW. Sixteenth Ave.
gers_id: a65c4997-5765-4b44-896d-14db084515c6
status: finished
publishable: true
held_reason: null
lon: -122.6936781
lat: 45.511899944444444
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000917
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000917.py
model_file: models/oregon/multnomah/models-by-gers/a65c4997-5765-4b44-896d-14db084515c6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6936781
  lat: 45.511899944444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007f24366964ac5ec063409bc184c1464032b89c0164ac5ec0bb3dad4786c14640a9ff07b364ac5ec0eb4b80ab86c14640c1e5b16664ac5ec0143bbfcd87c1464066d993c066ac5ec0559ade0f89c146405a1135d167ac5ec069cfc02385c1464091a3946b65ac5ec0ecb314da83c146401acf561465ac5ec05792e11d85c146407f24366964ac5ec063409bc184c14640
  bbox:
  - -122.6938365
  - 45.5118363
  - -122.6936039
  - 45.5119953
  index_anchor_offset_m: 3.71
---

# 93000917 — Long, A. G., House

1987 SW. Sixteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a65c4997-5765-4b44-896d-14db084515c6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000917.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 192m2 vs 35x42ft main block 137m2 includes porch/deck extents; modelled on footprint
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000917 — Long, A. G., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 1908, 2.5st+basement, 35x42ft rectangular +1st east porch, large hip roof 4 dormers (1 gable 3 hip), modillions, stone exterior chimney north, weatherboard, multi-pane sash, east front central flat-roof porch boxed columns triplets, tripartite oriel above porch. Photos east front gable dormer, north stone chimney

Model: bespoke `pipeline/manual/93000917.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 192 m2, GERS `a65c4997-5765-4b44-896d-14db084515c6`).
Eave 6.9 m, total 9.8 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Footprint 192m2 vs 35x42ft main block 137m2 includes porch/deck extents; modelled on footprint; Unseen elevations undocumented.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000917.py`; packet `models/oregon/by-gers/a65c4997-5765-4b44-896d-14db084515c6/model.gltf` +
`metadata.json` (101142 bytes, sha256 4c542ab6a4dbc015…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/93000917.py`: east flat-roof porch was a slab on two posts and the tripartite oriel above it was absent; added triplet-column porch and oriel bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
