---
nrhp_ref: '82003171'
nrhp_refs_all:
- '82003171'
name: Grace Lutheran Church of Barber
state: montana
county: Golden Valley
county_slug: golden_valley
city: Ryegate
address: W of Ryegate
gers_id: 12fca804-d5b0-4c81-afd9-9a74ec97979c
status: finished
publishable: true
held_reason: null
lon: -109.38270667272727
lat: 46.312376890909086
eave_height_m: 4.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003171
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003171.py
model_file: models/montana/golden_valley/models-by-gers/12fca804-d5b0-4c81-afd9-9a74ec97979c.gltf
index: models/montana/golden_valley/index.yaml
anchor:
  lon: -109.38270667272727
  lat: 46.312376890909086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 0103000000010000000b00000001d8254f7e585bc0f58bc866fd274740b9f715107f585bc01f0b7668fd274740e376c3117f585bc07f619e3afb27474024f323d97e585bc07f619e3afb274740ef528fd97e585bc092e634b0fa274740e9c369777e585bc092e634b0fa2747407e8340787e585bc0c28476f3f927474061cf8d9f7c585bc06e861bf0f9274740d8309e9c7c585bc0ddd330d7fd2747403678ba4e7e585bc09c12b5d9fd27474001d8254f7e585bc0f58bc866fd274740
  bbox:
  - -109.3827557
  - 46.312315
  - -109.3826057
  - 46.3124344
  index_anchor_offset_m: 260.08
---

# 82003171 — Grace Lutheran Church of Barber

W of Ryegate, Ryegate, Golden Valley County, Montana.

Status **finished**. GERS `12fca804-d5b0-4c81-afd9-9a74ec97979c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003171.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Steeple simplified
- Colours white per text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003171 Grace Lutheran Church of Barber — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 12fca804-d5b0-4c81-afd9-9a74ec97979c assumptive=True tier C distanceM 254.87
Evidence: 12fca804 NAMED Grace Lutheran Church 17 S Barber reassigned 255m accepted; f30c8c88/00ba997b nearer Barber houses rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003171.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003171.pdf (cache conflation/tierc-t4/cache/82003171-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Steeple simplified
- Colours white per text

Result: finished models/montana/golden_valley/models-by-gers/12fca804-d5b0-4c81-afd9-9a74ec97979c.gltf bytes=35695 sha256=68a11caf283aa3194be618c2f396ed18f4ec40f12d623ea96b20ae24eb974d29
