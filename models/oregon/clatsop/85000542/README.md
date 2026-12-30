---
nrhp_ref: '85000542'
nrhp_refs_all:
- '85000542'
name: US Post Office and Custom House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 750 Commercial St.
gers_id: f00b5a28-bdc5-4b8c-adc1-9a442ff058cf
status: finished
publishable: true
held_reason: null
lon: -123.83225444666667
lat: 46.18863715333334
eave_height_m: 9.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000542
  review: pipeline/manual-review/85000542-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: front corrected to 11-bay north facade (was south notch
    segment): pilaster row + entablature band added, entry arch moved to facade centre and narrowed, azimuth
    to north front; hipped red-tile roof behind parapet retained'
sculpt: sculpt.py
source_script: pipeline/manual/85000542.py
model_file: models/oregon/clatsop/models-by-gers/f00b5a28-bdc5-4b8c-adc1-9a442ff058cf.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83225444666667
  lat: 46.18863715333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01060000000200000001030000000100000005000000b966971444f55ec08fb5752623184740754820144af55ec00c61904f231847408da1f7214af55ec0af22484a1f1847401f74bff943f55ec04fbeea121f184740b966971444f55ec08fb57526231847400103000000010000000f000000f2bcaf253ff55ec0f2f8ac2127184740601e32e543f55ec05d67e84427184740c492173e47f55ec0515d0a5927184740528f7e4548f55ec0639ae95e27184740cf0c874a48f55ec0a5338bab25184740115e712747f55ec0ff36d5a42518474088bf812447f55ec07dd4ba6823184740cb7564f643f55ec0a7255646231847405a1943ef43f55ec04e3cb19822184740a801de5d42f55ec0bf81c98d22184740f6fa496b42f55ec0a6c3f98a2418474097827f5b41f55ec06a076d8324184740d943fb5841f55ec023275d442518474098b9652c3ff55ec0406e1a3625184740f2bcaf253ff55ec0f2f8ac2127184740
  bbox:
  - -123.8326497
  - 46.1884483
  - -123.8319792
  - 46.1887015
  index_anchor_offset_m: 21.06
---

# 85000542 — US Post Office and Custom House

750 Commercial St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `f00b5a28-bdc5-4b8c-adc1-9a442ff058cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000542.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: front corrected to 11-bay north facade (was south notch segment): pilaster row + entablature band added, entry arch moved to facade centre and narrowed, azimuth to north front; hipped red-tile roof behind parapet retained
