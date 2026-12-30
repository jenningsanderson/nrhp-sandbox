---
nrhp_ref: '99000777'
nrhp_refs_all:
- '99000777'
name: Coal Creek Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: US 2
gers_id: 7a662e87-96e4-4a20-8b6d-ca04959c9b37
status: finished
publishable: true
held_reason: null
lon: -113.65083884
lat: 48.4160956
eave_height_m: 2.6
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000777
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000777.py
model_file: models/montana/flathead/models-by-gers/7a662e87-96e4-4a20-8b6d-ca04959c9b37.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.65083884
  lat: 48.4160956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 010300000001000000050000004c2da578a6695cc0c77949ad4135484022c50089a6695cc0d1bf6e2244354840b636e8a6a8695cc0604c440944354840df9e8c96a8695cc056061f94413548404c2da578a6695cc0c77949ad41354840
  bbox:
  - -113.6509187
  - 48.4160638
  - -113.6507856
  - 48.4161418
  index_anchor_offset_m: 103.43
---

# 99000777 — Coal Creek Patrol Cabin

US 2, West Glacier, Flathead County, Montana.

Status **finished**. GERS `7a662e87-96e4-4a20-8b6d-ca04959c9b37`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000777.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch posts simplified
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000777 Coal Creek Patrol Cabin — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS 7a662e87-96e4-4a20-8b6d-ca04959c9b37 assumptive=True tier C distanceM 97.62
Evidence: Only building in 1km envelope: 7a662e87 (97.6m, 79.9m2) named Patrol Cabin; NRHP point locator offset, no competing candidate

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000777.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000777.pdf (cache conflation/tierc-t1/cache/99000777-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Porch posts simplified
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/7a662e87-96e4-4a20-8b6d-ca04959c9b37.gltf bytes=31594 sha256=76f5304d056f838145489924132ee851dff2958eb4618f9e242ea1cbb3cb25a7
