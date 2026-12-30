---
nrhp_ref: '78002290'
nrhp_refs_all:
- '78002290'
name: Taverner, George, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 912 Siskiyou Blvd.
gers_id: d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6
status: finished
publishable: true
held_reason: null
lon: -122.70036374444446
lat: 42.189381488888884
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002290
  review: pipeline/manual-review/78002290-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002290.py
model_file: models/oregon/jackson/models-by-gers/d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70036374444446
  lat: 42.189381488888884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000095d2d803d2ac5ec04c84b2953c18454005b93077d2ac5ec0edd79dee3c184540fa0d130dd2ac5ec03a419b1c3e184540dcacb0cfd2ac5ec04b36c3b23e1845404d96a47cd2ac5ec0aa807b9e3f184540e7cafb93d3ac5ec0a994e876401845406f078fdbd4ac5ec052e5c5d33c184540824d428ed2ac5ec035481c0d3b18454095d2d803d2ac5ec04c84b2953c184540
  bbox:
  - -122.7004918
  - 42.1893021
  - -122.7003183
  - 42.1894673
  index_anchor_offset_m: 3.43
---

# 78002290 — Taverner, George, House

912 Siskiyou Blvd., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
