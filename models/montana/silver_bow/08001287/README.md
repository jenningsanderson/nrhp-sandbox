---
nrhp_ref: 08001287
nrhp_refs_all:
- 08001287
name: Wold Barn
state: montana
county: Silver Bow
county_slug: silver_bow
city: Melrose
address: SW corner of jct. of Hecla and 3rd Sts.
gers_id: 3e3cd3b9-410f-4191-b12f-564c41d8ea39
status: finished
publishable: true
held_reason: null
lon: -112.68725630000002
lat: 45.630453779999996
eave_height_m: 5.9
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001287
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
source_script: pipeline/manual/08001287.py
model_file: models/montana/silver_bow/models-by-gers/3e3cd3b9-410f-4191-b12f-564c41d8ea39.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.68725630000002
  lat: 45.630453779999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1b.json
  footprint_wkb_hex: 010300000001000000050000009758198dfc2b5cc04018d3a7b0d04640f1d7648dfa2b5cc02e933c32b1d0464050c6f830fb2b5cc04ac851cab5d04640f646ad30fd2b5cc05c4de83fb5d046409758198dfc2b5cc04018d3a7b0d04640
  bbox:
  - -112.6873285
  - 45.6303911
  - -112.6871675
  - 45.6305478
  index_anchor_offset_m: 467090.39
---

# 08001287 — Wold Barn

SW corner of jct. of Hecla and 3rd Sts., Melrose, Silver Bow County, Montana.

Status **finished**. GERS `3e3cd3b9-410f-4191-b12f-564c41d8ea39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001287.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Text-only, photos not digitized
- Assumptive identity S of school, verify field/OSM

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001287 Wold Barn — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 3e3cd3b9-410f-4191-b12f-564c41d8ea39 assumptive=True tier N distanceM 13.09
Evidence: Queue lon -106.687 erroneous for Melrose; supplemental +1km at -112.687,45.6304: 3e3cd3b9 S of Melrose School W side Hecla accepted assumptive; 92e0a474 rejected Melrose School, 4b9a4a8d/8ca075be E-side houses rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001287.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001287.pdf (cache conflation/tierc-t4/cache/08001287-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Text-only, photos not digitized
- Assumptive identity S of school, verify field/OSM

Result: finished models/montana/silver_bow/models-by-gers/3e3cd3b9-410f-4191-b12f-564c41d8ea39.gltf bytes=36509 sha256=abc53dbf8889a86a6c56e805b048f283b4fafc5993e554f0ebb5ace84a6763c1
