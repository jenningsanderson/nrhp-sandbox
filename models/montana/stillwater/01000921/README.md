---
nrhp_ref: 01000921
nrhp_refs_all:
- 01000921
name: Torgrimson Place
state: montana
county: Stillwater
county_slug: stillwater
city: Fishtail
address: West Rosebud Rd.
gers_id: 3c17fb29-52c3-484c-b25c-cca07736ceea
status: finished
publishable: true
held_reason: null
lon: -109.54736424000001
lat: 45.39470536
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000921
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
source_script: pipeline/manual/01000921.py
model_file: models/montana/stillwater/models-by-gers/3c17fb29-52c3-484c-b25c-cca07736ceea.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.54736424000001
  lat: 45.39470536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000006792a2df08635bc0e4fed94587b246401335875a09635bc03f0e942584b2464062c499ba06635bc08df3925a83b24640b521b53f06635bc032e4d87a86b246406792a2df08635bc0e4fed94587b24640
  bbox:
  - -109.5474459
  - 45.3946336
  - -109.5472564
  - 45.3947532
  index_anchor_offset_m: 97.49
---

# 01000921 — Torgrimson Place

West Rosebud Rd., Fishtail, Stillwater County, Montana.

Status **finished**. GERS `3c17fb29-52c3-484c-b25c-cca07736ceea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000921.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Complex ag buildings not modeled
- Log courses suggested

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000921 Torgrimson Place — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 3c17fb29-52c3-484c-b25c-cca07736ceea assumptive=True tier C distanceM 89.51
Evidence: 3c17fb29 contains 467 West Rosebud Road 90m accepted assumptive log house; fb3284ec/c0ce3df8 N/E agricultural buildings rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000921.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000921.pdf (cache conflation/tierc-t4/cache/01000921-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Complex ag buildings not modeled
- Log courses suggested

Result: finished models/montana/stillwater/models-by-gers/3c17fb29-52c3-484c-b25c-cca07736ceea.gltf bytes=41926 sha256=9c0403c3648331e3f590431403ead96bdf90f4a3fe9070e6f3842e777d39730c
