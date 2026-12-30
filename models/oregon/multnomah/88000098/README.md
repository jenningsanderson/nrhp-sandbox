---
nrhp_ref: '88000098'
nrhp_refs_all:
- '88000098'
name: Campbell Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 530 NW Twenty-third Ave.
gers_id: 0a7700d6-2337-461f-820b-e59a5dd5935a
status: finished
publishable: true
held_reason: null
lon: -122.69826638125
lat: 45.52671644375
eave_height_m: 14
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000098
  review: pipeline/manual-review/88000098-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88000098.py
model_file: models/oregon/multnomah/models-by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69826638125
  lat: 45.52671644375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000da77a0a9b2ac5ec0c3b81b446bc34640e6817e95b2ac5ec0d1e80e6267c346407bfc3960b2ac5ec0c5b01e5267c34640b84bd180b0ac5ec09027936467c3464035c9d985b0ac5ec0efe714e467c34640710404ceadac5ec030d7a20568c34640957ec2d9adac5ec07c540d0c6ac346400c3cf71eaeac5ec0be1589096ac34640420a9e42aeac5ec008f7144a70c346407d810f14aeac5ec0c735994c70c346400620ff16aeac5ec020f12bd670c3464016342db1b2ac5ec0910832a770c34640c21ec99bb2ac5ec0c85bae7e6cc34640f96871c6b0ac5ec093d222916cc346401dcc26c0b0ac5ec0b7ae3d586bc34640da77a0a9b2ac5ec0c3b81b446bc34640
  bbox:
  - -122.6984065
  - 45.5265906
  - -122.6981082
  - 45.526881
  index_anchor_offset_m: 4.73
---

# 88000098 — Campbell Hotel

530 NW Twenty-third Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0a7700d6-2337-461f-820b-e59a5dd5935a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
