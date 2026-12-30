---
nrhp_ref: 08001014
nrhp_refs_all:
- 08001014
name: Lake McDonald Lodge Coffee Shop
state: montana
county: Flathead
county_slug: flathead
city: Lake McDonald, Glacier National Park
address: Lake McDonald Lodge Blvd.
gers_id: bf02f8f7-f1c0-4c40-940c-4353dbe89c53
status: finished
publishable: true
held_reason: null
lon: -113.87717260999995
lat: 48.62006949200003
eave_height_m: 4.0
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001014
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
source_script: pipeline/manual/08001014.py
model_file: models/montana/flathead/models-by-gers/bf02f8f7-f1c0-4c40-940c-4353dbe89c53.gltf
index: models/montana/flathead/index.yaml
---

# 08001014 — Lake McDonald Lodge Coffee Shop

Lake McDonald Lodge Blvd., Lake McDonald, Glacier National Park, Flathead County, Montana.

Status **finished**. GERS `bf02f8f7-f1c0-4c40-940c-4353dbe89c53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001014.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint is roof-outline scale (560m2 vs 372m2 plan); monitor/sculpture simplified
- Colours from B/W photos + text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001014 Lake McDonald Lodge Coffee Shop — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS bf02f8f7-f1c0-4c40-940c-4353dbe89c53 assumptive=True tier C distanceM 253.9
Evidence: Reassigned bf02f8f7 (253.9m, 560.1m2, 17.5x37.4m) named Jammer Joe's Grill & Pizzeria = current restaurant in Coffee Shop building, Jammer Joes place point at centroid; NRHP point offset N in woods, nearest candidates are lodge cabins; Nearest 6873d3a9/6e40991c/7fc0f2fd Bunkhouse (104-105m, Lake McDonald Lodge Loop addresses) rejected: lodge cabin row N; 878cd4fd Employee Dining Room (264.9m, 503.9m2) rejected: separately named building E

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001014.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001014.pdf (cache conflation/tierc-t1/cache/08001014-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 3} mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint is roof-outline scale (560m2 vs 372m2 plan); monitor/sculpture simplified
- Colours from B/W photos + text

Result: finished models/montana/flathead/models-by-gers/bf02f8f7-f1c0-4c40-940c-4353dbe89c53.gltf bytes=71073 sha256=25419674a578d6048b2908ebb134e91715a324541f4ffd719129c3756dccf35e
