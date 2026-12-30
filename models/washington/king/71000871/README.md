---
nrhp_ref: '71000871'
nrhp_refs_all:
- '71000871'
name: Alaska Trade Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1915-1919 1st Ave.
gers_id: 1937ce64-3968-4712-9137-511870a26d86
status: finished
publishable: true
held_reason: null
lon: -122.3420851
lat: 47.6104713
eave_height_m: 16.2
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000871
  review: pipeline/manual-review/71000871-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=5.0,
    massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/71000871.py
model_file: models/washington/king/models-by-gers/1937ce64-3968-4712-9137-511870a26d86.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.3420851
  lat: 47.6104713
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000900000002902452e4955ec07b66eec627ce47402c54ed89e4955ec0d4c55c0828ce47404dea1560e9955ec0c602ba8a20ce47404f0d8f58e6955ec0f70890fc1cce4740f6b3588ae4955ec0e4631cc81fce47402d776682e1955ec005cc327a24ce474092955f06e3955ec0b728b34126ce47408be9f81ee4955ec033445f8b27ce474002902452e4955ec07b66eec627ce4740
  bbox:
  - -122.3423691
  - 47.6102596
  - -122.341889
  - 47.6105967
  index_anchor_offset_m: 0.0
---

# 71000871 — Alaska Trade Building

1915-1919 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `1937ce64-3968-4712-9137-511870a26d86`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/71000871.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Parapet 16.2m from photo proportion; Overture height 25.7m rejected as incompatible with 4-5 stories
- Slope/alley level difference not modeled; side/rear rhythm inferred

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=5.0, massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
