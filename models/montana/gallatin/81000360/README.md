---
nrhp_ref: '81000360'
nrhp_refs_all:
- '81000360'
name: Dry Creek School
state: montana
county: Gallatin
county_slug: gallatin
city: Manhattan
address: E of Manhattan
gers_id: c8abf2d5-f5b5-4761-8182-891cabc2731c
status: finished
publishable: true
held_reason: null
lon: -111.21793996
lat: 45.87486318
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000360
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
source_script: pipeline/manual/81000360.py
model_file: models/montana/gallatin/models-by-gers/c8abf2d5-f5b5-4761-8182-891cabc2731c.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.21793996
  lat: 45.87486318
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000006b990cc7f3cd5bc09e94ee53faef4640a2cf4719f1cd5bc00f08196dfaef464085888a27f1cd5bc0f058c74cfdef46404e524fd5f3cd5bc07ee59c33fdef46406b990cc7f3cd5bc09e94ee53faef4640
  bbox:
  - -111.2180074
  - 45.8748269
  - -111.2178405
  - 45.8749176
  index_anchor_offset_m: 1.6
---

# 81000360 — Dry Creek School

E of Manhattan, Manhattan, Gallatin County, Montana.

Status **finished**. GERS `c8abf2d5-f5b5-4761-8182-891cabc2731c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000360.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Queue point 549m W of school; identity convergence strong
- Open cupola posts simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000360 Dry Creek School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS c8abf2d5-f5b5-4761-8182-891cabc2731c assumptive=True tier C distanceM 548.8
Evidence: Nearest 5f8ce319 (247m, 155.7m2, 1525 Dry Creek School Rd near) rejected: no school place, house cluster; Reassigned c8abf2d5 (549m E, 123.7m2, CONTAINS 1030 Dry Creek School Road, place Dry Creek School 18.5m): name+road convergence. Assumptive point offset only

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000360.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000360.pdf (cache conflation/tierc-t2/cache/81000360-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Queue point 549m W of school; identity convergence strong
- Open cupola posts simplified

Result: finished models/montana/gallatin/models-by-gers/c8abf2d5-f5b5-4761-8182-891cabc2731c.gltf bytes=41357 sha256=d7adb5577b7056300db117ee3f22199c436a712fef3d4f14c1fdea84a6e7afa7
