---
nrhp_ref: '94000862'
nrhp_refs_all:
- '94000862'
name: Dave's Texaco
state: montana
county: Blaine
county_slug: blaine
city: Chinook
address: 237 Pennsylvania St.
gers_id: b19ee2a5-e721-435b-b817-5170631efb33
status: finished
publishable: true
held_reason: null
lon: -109.23255043636364
lat: 48.5931709
eave_height_m: 3.36
total_height_m: 6.99
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000862
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000862.py
model_file: models/montana/blaine/models-by-gers/b19ee2a5-e721-435b-b817-5170631efb33.gltf
index: models/montana/blaine/index.yaml
anchor:
  lon: -109.23255043636364
  lat: 48.5931709
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000002d776682e14e5bc06f8912e3eb4b48404b4bf619e14e5bc06a9ec838eb4b4840f9dc09f6df4e5bc046c2ad71ec4b48409fbc7e77e14e5bc0bb48fce5ee4b4840c2ee8513e24e5bc0095c0d3fee4b4840f13ed873e34e5bc049fdab7df04b4840eaee95d4e44e5bc0157a5803ef4b4840fd906dcfe24e5bc09fdf9cb6eb4b4840d49e9273e24e5bc03a2e9919ec4b484063b83a00e24e5bc06accda5ceb4b48402d776682e14e5bc06f8912e3eb4b4840
  bbox:
  - -109.2327167
  - 48.5931159
  - -109.2324195
  - 48.5932767
  index_anchor_offset_m: 1.11
---

# 94000862 — Dave's Texaco

237 Pennsylvania St., Chinook, Blaine County, Montana.

Status **finished**. GERS `b19ee2a5-e721-435b-b817-5170631efb33`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000862.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FOOTPRINT MISMATCH FLAGGED: Microsoft ML polygon is a roof union (canopy/office arm + cottage/service arm offset in diagonal frame) with a step at u7.23 v-3.3..-0.47 that was not built; massing hand-zoned inside union, office/cottage/service extents inferred.
- Heights: canopy eave 3.55m vs Overture ML 3.36m; ridges/chimney by photo pitch, no text dimensions except service bay 20x27ft (built 6.1x8.2m).
- Sign lettering not modeled (photo reads EXXON, historic Texaco); blank panel only. A-frame hoist, tanker, neighbouring shed excluded.
- Brick chimney rendered in roof material (4-material palette); interior/nook detail not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
