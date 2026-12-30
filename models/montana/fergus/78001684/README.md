---
nrhp_ref: '78001684'
nrhp_refs_all:
- '78001684'
name: St. Joseph's Hospital
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: U.S. 87
gers_id: 34cdf339-eb0a-41ee-8c75-d4facae5335c
status: finished
publishable: true
held_reason: null
lon: -109.41924610999999
lat: 47.068521759999996
eave_height_m: 7.68
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001684
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Polygon is whole merged hospital complex (~82m NW-SE incl. additions and nursing-school
    block), not a single-period building; decomposition follows polygon steps. Separate boiler house/laundry
    buildings not in polygon, not modeled. Overture ML height 7.68m rejected vs 2.5-3 tall stories + parapet
    in photos.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001684.py
model_file: models/montana/fergus/models-by-gers/34cdf339-eb0a-41ee-8c75-d4facae5335c.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.41924610999999
  lat: 47.068521759999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000140000003387495dd75a5bc0a6b0f787d2884740368efdd1dc5a5bc0fd84b35bcb88474090696d1adb5a5bc0c3baf1eec888474073840ce4d95a5bc06aa33a1dc88847406281afe8d65a5bc0ddb243fcc38847402d26361fd75a5bc037fe4465c388474087a5811fd55a5bc0f19f6ea0c0884740164cfc51d45a5bc0a31694b3c18847403b8a73d4d15a5bc06f0f4240be88474011c30e63d25a5bc0cf4bc5c6bc88474018ce35ccd05a5bc07768588cba88474054008c67d05a5bc0f4893c49ba884740435953b4cd5a5bc07bbdfbe3bd8847405f605628d25a5bc04e266e15c48847408350dec7d15a5bc05aa0dd21c588474029eb3713d35a5bc02f771cf5c6884740cf9f36aad35a5bc0651a4d2ec6884740cdbe3caed75a5bc032c687d9cb884740da8cd310d55a5bc013cf7e49cf8847403387495dd75a5bc0a6b0f787d2884740
  bbox:
  - -109.4197278
  - 47.068185
  - -109.4188052
  - 47.0689249
  index_anchor_offset_m: 7.83
---

# 78001684 — St. Joseph's Hospital

U.S. 87, Lewistown, Fergus County, Montana.

Status **finished**. GERS `34cdf339-eb0a-41ee-8c75-d4facae5335c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001684.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and a half stories above grade and a lower floor half below grade
- crowned by a stone balustrade around a second floor roof deck
- stone parapet wall having blind arcading of rectangular spaces
- distinctive stone cross of the botonee type
- windows of the chapel on the southwest facade are two stories in height
- false-fronted gable that breaks the continuous stone parapet

## Footprint mismatch

Polygon is whole merged hospital complex (~82m NW-SE incl. additions and nursing-school block), not a single-period building; decomposition follows polygon steps. Separate boiler house/laundry buildings not in polygon, not modeled. Overture ML height 7.68m rejected vs 2.5-3 tall stories + parapet in photos.

## Gaps

- Bay counts on long facades estimated from photos pp.7,9 (no full elevation photo)
- Nursing school brick walls share stone wall material (single wall texture); distinguished by quoins/pediment/niche/concrete base
- Statue figures abstract (cylinder/sphere), plaque/sign blank no lettering
- Interior photos pp.1,11,13 not modeled
- Boiler/laundry separate buildings not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
