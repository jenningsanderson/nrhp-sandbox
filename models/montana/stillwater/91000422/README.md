---
nrhp_ref: '91000422'
nrhp_refs_all:
- '91000422'
name: Stoltz House
state: montana
county: Stillwater
county_slug: stillwater
city: Park City
address: 405 SW. First St.
gers_id: a43986e2-217a-42a3-8436-6520972b5171
status: finished
publishable: true
held_reason: null
lon: -108.91610539999999
lat: 45.62792678
eave_height_m: 3.35
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000422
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
source_script: pipeline/manual/91000422.py
model_file: models/montana/stillwater/models-by-gers/a43986e2-217a-42a3-8436-6520972b5171.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -108.91610539999999
  lat: 45.62792678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000c0b8af5ea03a5bc053e68b625ed046408aa251cba03a5bc0f74663a362d046401e59541fa33a5bc0bc00a02f62d04640536fb2b2a23a5bc083e0f1ed5dd04640c0b8af5ea03a5bc053e68b625ed04640
  bbox:
  - -108.9162062
  - 45.6278665
  - -108.9160382
  - 45.6280102
  index_anchor_offset_m: 278.31
---

# 91000422 — Stoltz House

405 SW. First St., Park City, Stillwater County, Montana.

Status **finished**. GERS `a43986e2-217a-42a3-8436-6520972b5171`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000422.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rear wing/enclosed NW porch inferred within rectangle
- Scalloped gable shingles not textured
- Dormers simplified gable forms

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000422 Stoltz House — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Stillwater (stillwater)  Match: matched GERS a43986e2-217a-42a3-8436-6520972b5171 assumptive=True tier B distanceM 272.1
Evidence: Near-point candidates rejected: 928cf1a6/6c0e9fc4 Park City High School (402/404 1st SE, place inside), 5ba15dd7 contains 322 1st SE - NRHP point offset into SE quadrant/school; Reassigned a43986e2 (272.1m, 163.0m2, 14.5x11.2m rotated rectangle, ML h6.96): contains exact 405 1st Street Southwest (listed 405 SW First St), neighbour sequence 406/415 1st SW confirms; height matches steep dormer peaks

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000422.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000422.pdf (cache conflation/missoula-singles-churn/cache/91000422-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 4} mean 3.7. Footprint-fit <2.5 => held demote.

### Gaps
- Rear wing/enclosed NW porch inferred within rectangle
- Scalloped gable shingles not textured
- Dormers simplified gable forms

Result: finished models/montana/stillwater/models-by-gers/a43986e2-217a-42a3-8436-6520972b5171.gltf bytes=66549 sha256=2dacf9d8a8450749e5b14faf2d9ff9d2430fe01994ab65ae0d720ee2cf8890cf
