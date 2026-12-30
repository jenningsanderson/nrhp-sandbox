---
nrhp_ref: '100011503'
nrhp_refs_all:
- '100011503'
name: Farmers Trading Company
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 120 South Main Street
gers_id: 1ddc54b2-6bd2-4f1f-99a0-3f21afe95ec6
status: finished
publishable: true
held_reason: null
lon: -108.91463115714285
lat: 45.2949609
eave_height_m: 5.78
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011503
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture ML footprint is a merged 35.0x34.6m L-shaped block including neighbouring
    Main St buildings. Model is only the store: 12.4m front on the east (Main St) edge at the southern
    portion (exposed south side, party wall north per photo), 25m deep west; rest of footprint left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100011503.py
model_file: models/montana/carbon/models-by-gers/1ddc54b2-6bd2-4f1f-99a0-3f21afe95ec6.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91463115714285
  lat: 45.2949609
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000007739db928b3a5bc0b9605fa1c5a54640ee9aeb8f8b3a5bc020240b98c0a54640c563f5fd8a3a5bc0b5e3e198c0a546403cc505fb8a3a5bc035bb4967bba546403920ae41843a5bc07077d66ebba546404b5d8d47843a5bc089dcc2a9c5a546407739db928b3a5bc0b9605fa1c5a54640
  bbox:
  - -108.9147689
  - 45.2947816
  - -108.9143223
  - 45.2950947
  index_anchor_offset_m: 13.67
---

# 100011503 — Farmers Trading Company

120 South Main Street, Bridger, Carbon County, Montana.

Status **finished**. GERS `1ddc54b2-6bd2-4f1f-99a0-3f21afe95ec6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Built of sandstone in the Western Commercial style
- build this Western Commercial style building from stone quarried in the west Bridger rims
- The building featured large plate glass windows

## Footprint mismatch

MAJOR: Overture ML footprint is a merged 35.0x34.6m L-shaped block including neighbouring Main St buildings. Model is only the store: 12.4m front on the east (Main St) edge at the southern portion (exposed south side, party wall north per photo), 25m deep west; rest of footprint left empty.

## Gaps

- NPS Text and Photos PDFs both return a 150x90 not-digitized placeholder PNG (1965 bytes) - no nomination text/photos via pdfhost; sculpted from Montana SHPO/Historic Montana text + modern and historic photographs viewed, labelled as such
- Store depth (25m) estimated from photo proportion vs merged footprint; not surveyed
- North party-wall and rear fenestration inferred, unseen in photos
- Blue storefront frieze is the modern gallery treatment in the photo; historic sign lettering not modeled
- Loft office / basement freight elevator are interior, not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
