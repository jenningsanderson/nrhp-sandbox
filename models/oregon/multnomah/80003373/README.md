---
nrhp_ref: '80003373'
nrhp_refs_all:
- '80003373'
name: Osborn Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 205 SE Grand Ave.
gers_id: 55147615-4a6f-43c4-b67c-470c07365ceb
status: finished
publishable: true
held_reason: null
lon: -122.66104737142858
lat: 45.521383785714285
eave_height_m: 11.9
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003373
  review: pipeline/manual-review/80003373-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/80003373.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003373.py
model_file: models/oregon/multnomah/models-by-gers/55147615-4a6f-43c4-b67c-470c07365ceb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66104737142858
  lat: 45.521383785714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000061b8d3251aa5ec03381c75cbec246408398953751aa5ec042cb5fc6b9c24640e51137024caa5ec0b31078bbb9c2464027d3b2ff4baa5ec0d56a5908bcc2464068942efd4baa5ec0a5c6df51bec24640d227a8974eaa5ec0b603bf57bec24640061b8d3251aa5ec03381c75cbec24640
  bbox:
  - -122.6612071
  - 45.5212931
  - -122.660888
  - 45.5214344
  index_anchor_offset_m: 1.59
---

# 80003373 — Osborn Hotel

205 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `55147615-4a6f-43c4-b67c-470c07365ceb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003373.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Ground-floor storefronts altered (text) - modelled as generic storefront openings, original segmental sash lost
- Overture heightM 16.2 exceeds 3-story+parapet form in photos/text; modelled total 14.3 to chimney, eave 11.9 - lidar height unexplained, flagged
- Belvedere omitted as removed before nomination; corner bay simplified

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/80003373.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
