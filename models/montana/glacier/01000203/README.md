---
nrhp_ref: '01000203'
nrhp_refs_all:
- '01000203'
name: Lee Creek Snowshoe Cabin
state: montana
county: Glacier
county_slug: glacier
city: Glacier National Park
address: NE corner of Glacier National Park
gers_id: 1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d
status: finished
publishable: true
held_reason: null
lon: -113.62387948
lat: 48.986374999999995
eave_height_m: 2.55
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000203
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
source_script: pipeline/manual/01000203.py
model_file: models/montana/glacier/models-by-gers/1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.62387948
  lat: 48.986374999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000da081fa5ed675cc06db87eb0427e48405ce49eaeee675cc097f5acb5417e4840d4ec269ded675cc009e5d8d53f7e4840ab2bfa9eec675cc0682f91c1407e4840da081fa5ed675cc06db87eb0427e4840
  bbox:
  - -113.623943
  - 48.9863231
  - -113.6238172
  - 48.9864102
  index_anchor_offset_m: 61.04
---

# 01000203 — Lee Creek Snowshoe Cabin

NE corner of Glacier National Park, Glacier National Park, Glacier County, Montana.

Status **finished**. GERS `1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000203.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch side partial enclosures simplified
- Log notch detail suggested by courses, not modeled per-log

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000203 Lee Creek Snowshoe Cabin — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS 1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d assumptive=True tier C distanceM 56.08
Evidence: Only building in 1km envelope: 1a09afe4 (56.1m, 44.4m2) Overture name 'Patrol Cabin' = Lee Creek Patrol Cabin alias in nomination; place 'Lee Creek Snowshoe Cabin' 80m E; NRHP point is locator offset SE, no competing candidate

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000203.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000203.pdf (cache conflation/montana-tierc-batchc/cache/01000203-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 4} mean 3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Porch side partial enclosures simplified
- Log notch detail suggested by courses, not modeled per-log

Result: finished models/montana/glacier/models-by-gers/1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d.gltf bytes=31578 sha256=f392585d26893602ec25a80bf931610bdb71146f68bc02fbfdc45374ca1e3a61
