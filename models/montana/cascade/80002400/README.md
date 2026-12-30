---
nrhp_ref: '80002400'
nrhp_refs_all:
- '80002400'
name: Belt Jail
state: montana
county: Cascade
county_slug: cascade
city: Belt
address: Castner St.
gers_id: f7588331-79f6-44a5-9206-ce11a93c94d4
status: finished
publishable: true
held_reason: null
lon: -110.92860799999998
lat: 47.3859906
eave_height_m: 3.65
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002400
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002400.py
model_file: models/montana/cascade/models-by-gers/f7588331-79f6-44a5-9206-ce11a93c94d4.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -110.92860799999998
  lat: 47.3859906
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f1d4230d6ebb5bc0e20511a969b147405c3d27bd6fbb5bc0f4a44c6a68b147403881e9b46ebb5bc079ebfcdb65b14740ce18e6046dbb5bc0664cc11a67b14740f1d4230d6ebb5bc0e20511a969b14740
  bbox:
  - -110.928695
  - 47.385921
  - -110.928529
  - 47.386037
  index_anchor_offset_m: 46.71
---

# 80002400 — Belt Jail

Castner St., Belt, Cascade County, Montana.

Status **finished**. GERS `f7588331-79f6-44a5-9206-ce11a93c94d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002400.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive size-based reassignment; verify stone jail identity in field/OSM
- Shed roof pitch approximated flat+parapet
- Barred windows suggested dark, no bar geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002400 Belt Jail — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS f7588331-79f6-44a5-9206-ce11a93c94d4 assumptive=True tier C distanceM 39.35
Evidence: Nearest cb2f05c5 (30.5m, 209.5m2, 21x20m, contains 33 Castner Street) rejected: 2.6x jail area, oversize/other building, cannot root 28x30ft stone jail in it; Reassigned f7588331 (39.4m, 87.5m2, rotated square): size/shape fits 80m2 jail; 37 Castner Street adjacent NE. Assumptive: no jail name/address point on footprint; 909f873b (46m, 113m2, S) rejected: 23 Castner Street house-scale S

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002400.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002400.pdf (cache conflation/montana-tierc-batchc/cache/80002400-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive size-based reassignment; verify stone jail identity in field/OSM
- Shed roof pitch approximated flat+parapet
- Barred windows suggested dark, no bar geometry

Result: finished models/montana/cascade/models-by-gers/f7588331-79f6-44a5-9206-ce11a93c94d4.gltf bytes=25278 sha256=2da2253f300f2cc7d467723be3e612a567bf92a2d3a96676c27ebef8c4b65ab6
