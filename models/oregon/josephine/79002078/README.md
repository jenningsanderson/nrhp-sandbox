---
nrhp_ref: '79002078'
nrhp_refs_all:
- '79002078'
name: Newell, Edwin, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 591 SW G St
gers_id: cf26a724-59da-4a1f-b421-0810ed775d69
status: finished
publishable: true
held_reason: null
lon: -123.33478555454545
lat: 42.44023149090909
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002078
  review: pipeline/manual-review/79002078-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002078.py
model_file: models/oregon/josephine/models-by-gers/cf26a724-59da-4a1f-b421-0810ed775d69.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.33478555454545
  lat: 42.44023149090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000f24d89da6cd55ec00e7a803859384540e17206906bd55ec079baa9375938454016139b8f6bd55ec08a4d75125b384540daaf96966cd55ec01f0d4c135b384540daaf96966cd55ec0e3361ac05b38454045bc75fe6dd55ec0e3361ac05b3845400f1ce1fe6dd55ec07a4a1817583845400f1945c56ed55ec00e0aef17583845400f1945c56ed55ec038d1538957384540f24d89da6cd55ec0a4117d8857384540f24d89da6cd55ec00e7a803859384540
  bbox:
  - -123.3348859
  - 42.4401713
  - -123.33469
  - 42.4403
  index_anchor_offset_m: 2.78
---

# 79002078 — Newell, Edwin, House

591 SW G St, Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `cf26a724-59da-4a1f-b421-0810ed775d69`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
