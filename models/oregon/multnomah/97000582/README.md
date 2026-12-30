---
nrhp_ref: '97000582'
nrhp_refs_all:
- '97000582'
name: Barnhart--Wright House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1828 NE. Knott St.
gers_id: 46727f61-8516-4f2e-9533-77ee504a60e4
status: finished
publishable: true
held_reason: null
lon: -122.6466729076923
lat: 45.541809715384616
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000582
  review: pipeline/manual-review/97000582-REVIEW.md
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
source_script: pipeline/manual/97000582.py
model_file: models/oregon/multnomah/models-by-gers/46727f61-8516-4f2e-9533-77ee504a60e4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6466729076923
  lat: 45.541809715384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000f682aa2c65a95ec0c180142b59c54640b5c4ca6864a95ec09701672959c546407f24366964a95ec0e514788258c54640b0f95d7d61a95ec03e18c27b58c54640e699f27c61a95ec09dd843fb58c54640284701a260a95ec0735996f958c546403468e89f60a95ec07ee772de5ac546407526c86361a95ec0a86620e05ac546401607866261a95ec01878ee3d5cc54640c1e5b16664a95ec054347b455cc54640ea645f6864a95ec037f3f5c65ac54640cc03fd2a65a95ec0f5317ac95ac54640f682aa2c65a95ec0c180142b59c54640
  bbox:
  - -122.6468002
  - 45.5417628
  - -122.6465225
  - 45.5418784
  index_anchor_offset_m: 0.91
---

# 97000582 — Barnhart--Wright House

1828 NE. Knott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `46727f61-8516-4f2e-9533-77ee504a60e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000582.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
