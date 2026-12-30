---
nrhp_ref: '100012443'
nrhp_refs_all:
- '100012443'
name: Bloch, William and Minna, House
state: washington
county: King
county_slug: king
city: Seattle
address: 1439 E Prospect St
gers_id: 0cfd7319-c384-4c92-8e6a-6c16eac927f9
status: finished
publishable: true
held_reason: null
lon: -122.31287133076923
lat: 47.628249030769226
eave_height_m: 6.9
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012443
  review: pipeline/manual-review/100012443-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100012443.py
model_file: models/washington/king/models-by-gers/0cfd7319-c384-4c92-8e6a-6c16eac927f9.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.31287133076923
  lat: 47.628249030769226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000a4d3049b04945ec00bad985b6bd04740b0f4eb9804945ec046aba45f6cd04740611a868f08945ec051e3946f6cd047401f590a9208945ec0057a97416bd047408463963d09945ec05878f2446bd0474096a0754309945ec08f97248568d04740f72ae8ac05945ec0addee17668d04740980ba6ab05945ec05998cf0369d04740756671b504945ec0069a740069d047404be7c3b304945ec0caf154d169d0474051a7977304945ec0a072a7cf69d04740fea83c7004945ec076edc15a6bd04740a4d3049b04945ec00bad985b6bd04740
  bbox:
  - -122.3130654
  - 47.628188
  - -122.3127709
  - 47.6283092
  index_anchor_offset_m: 0.0
---

# 100012443 — Bloch, William and Minna, House

1439 E Prospect St, Seattle, King County, Washington.

Status **finished**. GERS `0cfd7319-c384-4c92-8e6a-6c16eac927f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012443.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Substitute source labelled; NRHP nomination not digitized at sculpt time
- Overture height 6.4m ML rejected vs 3-story text
- South/west porch detail simplified

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
