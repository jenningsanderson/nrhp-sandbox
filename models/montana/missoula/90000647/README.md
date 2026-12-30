---
nrhp_ref: '90000647'
nrhp_refs_all:
- '90000647'
- '90000660'
name: Missoula Mercantile
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 114 N. Higgins Ave.
gers_id: 513ab424-a9b3-4ae2-9c3a-6c38e8f3584c
status: finished
publishable: true
held_reason: null
lon: -113.99442420000001
lat: 46.87032033333333
eave_height_m: 13.78
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000647
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000647.py
model_file: models/montana/missoula/models-by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99442420000001
  lat: 46.87032033333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000006000000d274d1ebaa7f5cc0a4c112b46e6f47400c0b49c1ae7f5cc045d03d90616f4740ab2c65749b7f5cc020894d1a596f474077532525987f5cc0020352ac646f4740f491efada37f5cc0f941a7316b6f4740d274d1ebaa7f5cc0a4c112b46e6f4740
  bbox:
  - -113.9950412
  - 46.8699067
  - -113.9936612
  - 46.8705659
  index_anchor_offset_m: 13.17
---

# 90000647 — Missoula Mercantile

114 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `513ab424-a9b3-4ae2-9c3a-6c38e8f3584c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000647.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story stretcher bond brick, flat parapeted roof, arcaded and dentilated cornice, eight south bays, five west bays
- west recessed cast iron entry, semicircular fan canopy, massive Ionic pilasters, projecting hip roof commercial bay, ornamental cast iron SW corner pier
- south arcaded corbelling/dentilation over concrete belt, narrow windows Colonial Revival hoods, brick pilasters + cast iron posts, canvas awnings, two recessed entries
- north sections 60ft Garden City Drug / 50ft six bays / 120ft fourteen bays header-arch + iron plates, corrugated shed loading enclosure
- east Pattee three-tier header arch second, two-tier first, 2/2 wood windows

## Gaps

- MAJOR FOOTPRINT MISMATCH: Overture polygon/name/height are modern Residence Inn Missoula Downtown 96.6x47.7m; historic facades modeled on polygon street edges, north/east fenestration proportional; coordinator review before manifest merge.
- Bricked-in windows read as outlines; signs blank; Garden City Drug north section included in mapping.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
