---
nrhp_ref: '81000347'
nrhp_refs_all:
- '81000347'
name: Lower Bridger School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: E of Bozeman
gers_id: ea10ed56-b90a-4167-886f-460bf7b1b21c
status: finished
publishable: true
held_reason: null
lon: -110.93184334
lat: 45.711688300000006
eave_height_m: 3.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000347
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
source_script: pipeline/manual/81000347.py
model_file: models/montana/gallatin/models-by-gers/ea10ed56-b90a-4167-886f-460bf7b1b21c.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.93184334
  lat: 45.711688300000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d0e68244a4bb5bc03a048e041adb464094b7c8e2a3bb5bc078b81d1a16db46400c95dae6a1bb5bc054c8957a16db464048c49448a2bb5bc0161406651adb4640d0e68244a4bb5bc03a048e041adb4640
  bbox:
  - -110.9319011
  - 45.711612
  - -110.9317567
  - 45.711743
  index_anchor_offset_m: 1.64
---

# 81000347 — Lower Bridger School

E of Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `ea10ed56-b90a-4167-886f-460bf7b1b21c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive reassignment to 7001 Bridger Canyon; verify school vs house in field/OSM
- Footprint larger than photo school (ML merge/privies?)
- Privies S not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000347 Lower Bridger School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS ea10ed56-b90a-4167-886f-460bf7b1b21c assumptive=True tier C distanceM 964.6
Evidence: Place 'Lower Bridger School' inside 3c228c9d (453.4m2, 7003 Bridger Canyon Rd, 855m N of queue pt) rejected as root: expanded fire hall/community building, oversize merged vs one-room school; Reassigned ea10ed56 (965m, 127.5m2 11.2x14.6, 7001 Bridger Canyon Rd, 150m NW of place point): only school-scale building at Kelly Canyon corner. Assumptive; Nearest a1b7e48b (98m, 64.8m2) rejected: no name/address convergence, S of corner site

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000347.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000347.pdf (cache conflation/tierc-t2/cache/81000347-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive reassignment to 7001 Bridger Canyon; verify school vs house in field/OSM
- Footprint larger than photo school (ML merge/privies?)
- Privies S not modeled

Result: finished models/montana/gallatin/models-by-gers/ea10ed56-b90a-4167-886f-460bf7b1b21c.gltf bytes=28826 sha256=99c8f1bf934f55c22cdba185675619e84b5fc284d33b033920ea36fcdd3e520d
