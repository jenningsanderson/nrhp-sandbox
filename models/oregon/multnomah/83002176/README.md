---
nrhp_ref: '83002176'
nrhp_refs_all:
- '83002176'
name: White, Catherine, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1924 SE 14th Ave.
gers_id: 26f41275-db27-4ae3-b094-f4fda7237d8b
status: finished
publishable: true
held_reason: null
lon: -122.69085956
lat: 45.5119798
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002176
  review: pipeline/manual-review/83002176-REVIEW.md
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
source_script: pipeline/manual/83002176.py
model_file: models/oregon/multnomah/models-by-gers/26f41275-db27-4ae3-b094-f4fda7237d8b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69085956
  lat: 45.5119798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000911557f036ac5ec0604260408ac14640618e1ebf37ac5ec09b8823b48ac14640baed8c0038ac5ec0bfc062c389c14640255cc82338ac5ec072f508da89c146406cda7ba738ac5ec02bd9b11188c1464007d0effb37ac5ec0670b08ad87c14640b4ffa61c38ac5ec02cc5443987c146409779066836ac5ec0d37f7b4386c14640f6813f5736ac5ec020a7f97486c1464079d6242e36ac5ec06e72535e86c146407f7fefdb35ac5ec067ddf58887c14640d8c7540b36ac5ec0ea8dffa787c146403e343d7235ac5ec0ef44ffba89c14640a8401cda36ac5ec04e61a5828ac14640911557f036ac5ec0604260408ac14640
  bbox:
  - -122.6909579
  - 45.5119099
  - -122.6907621
  - 45.5120454
  index_anchor_offset_m: 1.16
---

# 83002176 — White, Catherine, House

1924 SE 14th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `26f41275-db27-4ae3-b094-f4fda7237d8b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002176.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
