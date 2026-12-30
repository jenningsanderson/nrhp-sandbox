---
nrhp_ref: 08000334
nrhp_refs_all:
- 08000334
name: Logan Pass Visitor Center
state: montana
county: Glacier
county_slug: glacier
city: Saint Mary
address: Going-to-the-Sun Rd., 18 mi. W. of US 89
gers_id: d34187a3-eec7-4654-9f1d-9404fdb90495
status: finished
publishable: true
held_reason: null
lon: -113.71891447099995
lat: 48.69718603800004
eave_height_m: 4.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000334
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08000334.py
model_file: models/montana/glacier/models-by-gers/d34187a3-eec7-4654-9f1d-9404fdb90495.gltf
index: models/montana/glacier/index.yaml
---

# 08000334 — Logan Pass Visitor Center

Going-to-the-Sun Rd., 18 mi. W. of US 89, Saint Mary, Glacier County, Montana.

Status **finished**. GERS `d34187a3-eec7-4654-9f1d-9404fdb90495`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000334.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos not digitized; form from Section 7 text only
- Upper/lower/canopy roof junctions simplified to footprint gable + upper block
- Colours from text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000334 Logan Pass Visitor Center — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS d34187a3-eec7-4654-9f1d-9404fdb90495 assumptive=True tier C distanceM 211.44
Evidence: d34187a3 (211.4m, 637.8m2) named Logan Pass Visitor Center, contains Logan Pass VC place, accepted: footprint = upper+canopy+lower complex, NRHP point at pass/parking; 442f0a86 (252m, 75.6m2 unnamed) rejected: outbuilding scale

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000334.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000334.pdf (cache conflation/tierc-t1/cache/08000334-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Photos not digitized; form from Section 7 text only
- Upper/lower/canopy roof junctions simplified to footprint gable + upper block
- Colours from text

Result: finished models/montana/glacier/models-by-gers/d34187a3-eec7-4654-9f1d-9404fdb90495.gltf bytes=60874 sha256=f8d0ee626f84032ff256498077967e3a6fb74a09ca15966f8896128b0161319e
