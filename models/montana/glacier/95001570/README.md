---
nrhp_ref: '95001570'
nrhp_refs_all:
- '95001570'
name: Many Glacier Barn and Bunkhouse
state: montana
county: Glacier
county_slug: glacier
city: St. Mary
address: Glacier Rt. 3 at Apikuni Flat, Glacier NP
gers_id: 41d8eed1-ec29-4a03-bdb2-2312329001cd
status: finished
publishable: true
held_reason: null
lon: -113.64367622500001
lat: 48.8016239375
eave_height_m: 3.85
total_height_m: 6.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001570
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
source_script: pipeline/manual/95001570.py
model_file: models/montana/glacier/models-by-gers/41d8eed1-ec29-4a03-bdb2-2312329001cd.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.64367622500001
  lat: 48.8016239375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000008000000e037746932695cc0cf92b6a79a664840bd337ff131695cc0520141ca99664840fffa326230695cc01c78b5dc996648409aa8ef4630695cc09182024a9e6648406f939bf232695cc0e52439059e66484081fe8c1c33695cc04b8050cd9b664840e6536c7132695cc0873cddd49b664840e037746932695cc0cf92b6a79a664840
  bbox:
  - -113.6437446
  - 48.8015683
  - -113.6435716
  - 48.8017056
  index_anchor_offset_m: 56.11
---

# 95001570 — Many Glacier Barn and Bunkhouse

Glacier Rt. 3 at Apikuni Flat, Glacier NP, St. Mary, Glacier County, Montana.

Status **finished**. GERS `41d8eed1-ec29-4a03-bdb2-2312329001cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001570.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bunkhouse contributing building not modeled (defe2b84 vs 3cae4f45 ambiguity, concession bunkhouse excluded per text)
- Catslide/shed roof junctions simplified to main gable + lean-tos
- Colours from B/W photos + text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95001570 Many Glacier Barn and Bunkhouse — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS 41d8eed1-ec29-4a03-bdb2-2312329001cd assumptive=True tier C distanceM 49.47
Evidence: Nearest 41d8eed1 (49.5m, 156.2m2, irregular 13x15m) accepted: Overture name 'Barn', contains 35 Many Glacier Concession Barn Road; irregular plan matches text irregular barn+catslide+shed; 3cae4f45 Residence (98.8m, contains place Many Glacier Bunkhouse + 27 Barn Rd) and defe2b84 Bunkhouse (102m, 29 Barn Rd) rejected for barn entry: bunkhouse/concession buildings NW; text excludes adjacent concession bunkhouse and bunkhouse identity between the two is ambiguous, so bunkhouse not modeled rather than forced; eb9123bb Barn (106m, 192m2, 33 Barn Rd) rejected: second barn NE, farther, not the HS-486 barn south of road at NRHP point

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001570.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001570.pdf (cache conflation/montana-tierc-batchc/cache/95001570-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 3.5, 'materials': 3.5, 'footprintFit': 4} mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Bunkhouse contributing building not modeled (defe2b84 vs 3cae4f45 ambiguity, concession bunkhouse excluded per text)
- Catslide/shed roof junctions simplified to main gable + lean-tos
- Colours from B/W photos + text

Result: finished models/montana/glacier/models-by-gers/41d8eed1-ec29-4a03-bdb2-2312329001cd.gltf bytes=42073 sha256=d4a63045fb9d4ed92a154a1375c5ac32997c52f0b77dd4cc97333c46a0cd9da7
