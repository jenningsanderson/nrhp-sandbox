---
nrhp_ref: '86000353'
nrhp_refs_all:
- '86000353'
name: Loneman Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Access via Loneman Mountain Trail
gers_id: be274243-0e50-4c72-9d50-46ed3cc1d548
status: finished
publishable: true
held_reason: null
lon: -113.7695915
lat: 48.48906204
eave_height_m: 5.55
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000353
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
source_script: pipeline/manual/86000353.py
model_file: models/montana/flathead/models-by-gers/be274243-0e50-4c72-9d50-46ed3cc1d548.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.7695915
  lat: 48.48906204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 010300000001000000050000006eef648140715cc00b2769fe983e4840d313967840715cc0f2b0506b9a3e484097f5acb541715cc040aabc789a3e484032d17bbe41715cc05820d50b993e48406eef648140715cc00b2769fe983e4840
  bbox:
  - -113.7696377
  - 48.489044
  - -113.76956
  - 48.4890891
  index_anchor_offset_m: 65.7
---

# 86000353 — Loneman Fire Lookout

Access via Loneman Mountain Trail, West Glacier, Flathead County, Montana.

Status **finished**. GERS `be274243-0e50-4c72-9d50-46ed3cc1d548`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000353.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Catwalk railing posts simplified
- Colours from B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000353 Loneman Fire Lookout — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS be274243-0e50-4c72-9d50-46ed3cc1d548 assumptive=True tier C distanceM 63.33
Evidence: Only building in 1km: be274243 (63.3m, 27.1m2) named Loneman Lookout, Loneman Mountain Lookout place at footprint; footprint = cab+catwalk

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000353.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000353.pdf (cache conflation/tierc-t1/cache/86000353-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4, 'materials': 3.5, 'footprintFit': 4} mean 3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Catwalk railing posts simplified
- Colours from B/W photo

Result: finished models/montana/flathead/models-by-gers/be274243-0e50-4c72-9d50-46ed3cc1d548.gltf bytes=34485 sha256=13b2013719ca9952b4868bdb1dbdb356252a42de1836fdb548bfc9a0289fc776
