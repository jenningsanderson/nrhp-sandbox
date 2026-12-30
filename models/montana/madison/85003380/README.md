---
nrhp_ref: '85003380'
nrhp_refs_all:
- '85003380'
name: Saint Mary of the Assumption
state: montana
county: Madison
county_slug: madison
city: Laurin
address: Off MT 287
gers_id: bd77306d-739c-464c-bf4b-028486eeabd5
status: finished
publishable: true
held_reason: null
lon: -112.12066956666668
lat: 45.35408146666667
eave_height_m: 5.4
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003380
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
source_script: pipeline/manual/85003380.py
model_file: models/montana/madison/models-by-gers/bd77306d-739c-464c-bf4b-028486eeabd5.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.12066956666668
  lat: 45.35408146666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1b.json
  footprint_wkb_hex: 0103000000010000000f0000009b898e89b9075cc06a7b05b353ad46402e0fe37fbc075cc0dc227a6352ad4640b8c777cebb075cc0ef99db734fad4640e98596d0b8075cc0bfe1f4e450ad4640843353b5b8075cc06c87759950ad4640b48c79c2b7075cc0e88eb40a51ad4640e36c3a02b8075cc0b84c970f52ad4640a294b5f2b7075cc0006f264b52ad4640a294b5f2b7075cc02f7df9ae52ad46403166a60fb8075cc0a07a5a3453ad464031abc145b8075cc0520b259353ad46405a6f8a7db8075cc0c9b150c653ad46404877c6adb8075cc04c48b59954ad4640307777aeb9075cc03a819f2754ad46409b898e89b9075cc06a7b05b353ad4640
  bbox:
  - -112.1208801
  - 45.3539872
  - -112.1205908
  - 45.3541443
  index_anchor_offset_m: 986.95
---

# 85003380 — Saint Mary of the Assumption

Off MT 287, Laurin, Madison County, Montana.

Status **finished**. GERS `bd77306d-739c-464c-bf4b-028486eeabd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003380.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tower octagon suggested square+spire
- Dormers simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003380 Saint Mary of the Assumption — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS bd77306d-739c-464c-bf4b-028486eeabd5 assumptive=True tier C distanceM 8.7
Evidence: Queue point ~1km E of Laurin; supplemental +1km at published church coords: bd77306d NAMED Saint Mary of the Assumption Catholic Church accepted; d797dc84/d51f996f ML splits of same church rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003380.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003380.pdf (cache conflation/tierc-t4/cache/85003380-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 4} mean 3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Tower octagon suggested square+spire
- Dormers simplified

Result: finished models/montana/madison/models-by-gers/bd77306d-739c-464c-bf4b-028486eeabd5.gltf bytes=81925 sha256=bd0ae2a1c246f97441f21b9a1188998cf724314b5d85307e05725948a0168e83
