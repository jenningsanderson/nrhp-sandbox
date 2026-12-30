---
nrhp_ref: '86002777'
nrhp_refs_all:
- '86002777'
name: House at 916 Preston Avenue
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 916 Preston Ave.
gers_id: fdd49909-8857-4d4a-9ccd-30358b692566
status: finished
publishable: true
held_reason: null
lon: -115.35274216
lat: 47.59719158
eave_height_m: 3.15
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002777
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
source_script: pipeline/manual/86002777.py
model_file: models/montana/sanders/models-by-gers/fdd49909-8857-4d4a-9ccd-30358b692566.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35274216
  lat: 47.59719158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 0103000000010000000500000014e2db0594d65cc0ba81a73572cc4740f56970b694d65cc0b59c95fe6fcc474026e0d74892d65cc0864c439e6ecc47404458439891d65cc020f12bd670cc474014e2db0594d65cc0ba81a73572cc4740
  bbox:
  - -115.3528267
  - 47.5971258
  - -115.3526364
  - 47.5972354
  index_anchor_offset_m: 36.66
---

# 86002777 — House at 916 Preston Avenue

916 Preston Ave., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `fdd49909-8857-4d4a-9ccd-30358b692566`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002777.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive sequence reassignment, no 916 address point; field/OSM verification needed
- Garage NW of house not modeled
- Colours from B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002777 House at 916 Preston Avenue — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS fdd49909-8857-4d4a-9ccd-30358b692566 assumptive=True tier C distanceM 31.53
Evidence: Nearest 1fcdc66b (30.2m, 78m2) rejected: 906 Preston Avenue West address at its edge, sequence position is 906 not 916; Reassigned fdd49909 (31.5m, 98.8m2): next house NW in Preston sequence 904 eef9277d (contains 904) -> 906 1fcdc66b -> fdd49909 unaddressed -> 112 Park 62d01dec claimed -> 1012 Preston 86002776 NW; hip-house scale fits 1.5-story form. Assumptive: no 916 address point in latest Overture; eef9277d rejected contains 904 Preston; 62d01dec rejected already claimed House at 112 Park Street

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002777.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002777.pdf (cache conflation/montana-tierc-batchc/cache/86002777-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 3, 'footprintFit': 3} mean 3.2. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive sequence reassignment, no 916 address point; field/OSM verification needed
- Garage NW of house not modeled
- Colours from B/W photo

Result: finished models/montana/sanders/models-by-gers/fdd49909-8857-4d4a-9ccd-30358b692566.gltf bytes=54924 sha256=391b8c59bdcc9ca72b0162c94a6e173492cbc6e2f32260502eabe3eddc965eb0
