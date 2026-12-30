---
nrhp_ref: '74001691'
nrhp_refs_all:
- '74001691'
name: Smeede Hotel
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 767 Willamette St.
gers_id: dd11d549-c4c0-4e6a-82c7-f19309bac595
status: finished
publishable: true
held_reason: null
lon: -123.09245123999999
lat: 44.05148594
eave_height_m: 11.4
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001691
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001691.py
model_file: models/oregon/lane/models-by-gers/dd11d549-c4c0-4e6a-82c7-f19309bac595.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09245123999999
  lat: 44.05148594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ec2ef598edc55ec06a2fa2ed98064640c2af4797edc55ec0d27c84509406464090e51368e6c55ec0e4b9635694064640ba64c169e6c55ec0e7acaaf298064640ec2ef598edc55ec06a2fa2ed98064640
  bbox:
  - -123.0926268
  - 44.0514012
  - -123.0921879
  - 44.0515426
  index_anchor_offset_m: 3.84
---

# 74001691 — Smeede Hotel

767 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `dd11d549-c4c0-4e6a-82c7-f19309bac595`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001691.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- HOTEL/SMEEDE lettering and sign not modelled; rear extension fenestration inferred from side rhythm (text: 2nd/3rd side elevations exposed)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001691 Smeede Hotel — REVIEW**

Status: **publishable**

Evidence: Nomination text read, photo viewed. 1884-85 3-story brick, 52ft front (footprint west edge 15.6m matches) extended rear through block (35.1m), 5-bay round-arch stucco facade, elliptic side arches, corner pilasters, dentil cornice + central pediment, canopy, balcony, brick flues.

Iteration: Render1 viewpoint showed only dark side/rear; render2 west principal viewpoint (az -60) vs photo: pale stucco front, arched bays, pediment/cornice read correctly.

Gaps: HOTEL lettering/sign not modelled; rear-extension fenestration from side rhythm (text: side elevations exposed). No Overture height; heights from text/photo.

Script: `pipeline/manual/74001691.py` · Renders: render1, render2

### Independent review (iteration 3, reviewer did not sculpt) — verdict: publishable (held=false preserved)

Read cached nomination Text; viewed nomination Photo (west front); viewed render2, script, metadata.

Fixes: Central pediment was buried behind the cornice band and brick flues oversize vs photo: pediment widened 5.2->6.4m, raised apex 13.35->14.0m and moved proud of cornice, flues reduced 12.9->12.35m/0.85->0.7m. Render3 viewed: pediment triangle reads above stucco front, flues subdued.

Remaining: HOTEL/SMEEDE lettering/sign not modelled; rear-extension fenestration inferred from side rhythm; canopy/balcony simplified.

Renders: render1, render2, render3 (painter-sort artifacts in PNG are render-only; glTF double-sided). Metadata iterations=3 with `independentReview`.
