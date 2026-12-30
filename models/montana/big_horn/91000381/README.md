---
nrhp_ref: '91000381'
nrhp_refs_all:
- '91000381'
name: Tupper, J. S., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 502 N. Cody
gers_id: 11816589-ff5f-4d38-9538-005ec86dde66
status: finished
publishable: true
held_reason: null
lon: -107.61094272857143
lat: 45.73351984285715
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000381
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
source_script: pipeline/manual/91000381.py
model_file: models/montana/big_horn/models-by-gers/11816589-ff5f-4d38-9538-005ec86dde66.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61094272857143
  lat: 45.73351984285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1c.json
  footprint_wkb_hex: 010300000001000000070000007b7d52921ae75ac00206eee5e3dd4640d40ad3f71ae75ac02c859be7e3dd4640934957fa1ae75ac05cc7b8e2e2dd4640425a081717e75ac03f52e9cce2dd46409b5d521017e75ac0a9a04731e5dd46405e1f8c8e1ae75ac008d79244e5dd46407b7d52921ae75ac00206eee5e3dd4640
  bbox:
  - -107.6110216
  - 45.7334839
  - -107.6107827
  - 45.7335592
  index_anchor_offset_m: 9967.7
---

# 91000381 — Tupper, J. S., House

502 N. Cody, Hardin, Big Horn County, Montana.

Status **finished**. GERS `11816589-ff5f-4d38-9538-005ec86dde66`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000381.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Thin long footprint merges house+porch+rear addition
- Colours B/W

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000381 Tupper, J. S., House — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 11816589-ff5f-4d38-9538-005ec86dde66 assumptive=True tier C distanceM 4.13
Evidence: Queue/nomination UTM point ~10km W of Hardin (10 buildings/1km, no Cody); supplemental +1km at Overture 502 North Cody Avenue address point: 11816589 4m from address accepted; bf2ed50f rejected contains 512 Cody, bc1be111 contains 514

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000381.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000381.pdf (cache conflation/tierc-t4/cache/91000381-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Thin long footprint merges house+porch+rear addition
- Colours B/W

Result: finished models/montana/big_horn/models-by-gers/11816589-ff5f-4d38-9538-005ec86dde66.gltf bytes=52619 sha256=d70097cb422201195172afff27928dfc9eede51bbd1e237455d2f08449f3e8ae
