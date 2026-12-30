---
nrhp_ref: '86002949'
nrhp_refs_all:
- '86002949'
name: Sandstone and Cobblestone Schools
state: montana
county: Stillwater
county_slug: stillwater
city: Absarokee
address: Main St.
gers_id: 483bca08-7baa-41f4-994f-41ce8e4ff1ed
status: finished
publishable: true
held_reason: null
lon: -109.44561714285715
lat: 45.51666771428571
eave_height_m: 6.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002949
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
source_script: pipeline/manual/86002949.py
model_file: models/montana/stillwater/models-by-gers/483bca08-7baa-41f4-994f-41ce8e4ff1ed.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.44561714285715
  lat: 45.51666771428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1c.json
  footprint_wkb_hex: 0103000000010000000700000098dd9387855c5bc01d3c139a24c24640eae923f0875c5bc032772d211fc2464028b85851835c5bc0e675c4211bc246400c0742b2805c5bc0077c7e1821c24640bcb376db855c5bc0b742588d25c246408658fd11865c5bc08201840f25c2464098dd9387855c5bc01d3c139a24c24640
  bbox:
  - -109.445797
  - 45.516453
  - -109.445355
  - 45.516771
  index_anchor_offset_m: 716.92
---

# 86002949 — Sandstone and Cobblestone Schools

Main St., Absarokee, Stillwater County, Montana.

Status **finished**. GERS `483bca08-7baa-41f4-994f-41ce8e4ff1ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002949.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Merged complex footprint wider than Cobblestone alone
- Sandstone School not modeled
- HIGH SCHOOL slab no lettering

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002949 Sandstone and Cobblestone Schools — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 483bca08-7baa-41f4-994f-41ce8e4ff1ed assumptive=True tier C distanceM 0.0
Evidence: Queue point ~700m S; supplemental +1km at Overture Cobblestone place 142 S Woodard: 483bca08 contains place accepted, footprint merges complex; a54b5f2c adjacent E rejected as separate/Sandstone-side polygon; 7d8df9ea rejected Absarokee Elementary

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002949.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002949.pdf (cache conflation/tierc-t4/cache/86002949-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Merged complex footprint wider than Cobblestone alone
- Sandstone School not modeled
- HIGH SCHOOL slab no lettering

Result: finished models/montana/stillwater/models-by-gers/483bca08-7baa-41f4-994f-41ce8e4ff1ed.gltf bytes=97335 sha256=e201f21dd6fc8fcbf9616ecc284f7b56c82693990a978c5a036191b053d34593
