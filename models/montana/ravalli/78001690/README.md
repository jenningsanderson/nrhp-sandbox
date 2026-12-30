---
nrhp_ref: '78001690'
nrhp_refs_all:
- '78001690'
name: Daly, Marcus, Memorial Hospital
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 211 S. 4th St.
gers_id: 98a9bfa9-f18f-4f58-89ad-d46c96b7bab7
status: finished
publishable: true
held_reason: null
lon: -114.16041359285714
lat: 46.24511901428571
eave_height_m: 6.94
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001690
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001690.py
model_file: models/montana/ravalli/models-by-gers/98a9bfa9-f18f-4f58-89ad-d46c96b7bab7.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.16041359285714
  lat: 46.24511901428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000e0000002baf4b43438a5cc0bb140d08631f4740ef4ee383438a5cc0422e2757671f47402fea494f478a5cc042a4f0ea661f474088a87812478a5cc015ea44dd621f47400ce9f010468a5cc06e1ba1fa621f47406b67f393458a5cc04f07b29e5a1f4740cb2a114d458a5cc08ac33ea65a1f4740d734ef38458a5cc0e428e55a591f474008944db9428a5cc0857cd0b3591f47405bc0bae0428a5cc0adad8ed25b1f474037a2201d438a5cc070cbec985f1f47401a8fadc2418a5cc0c3f759c05f1f47405b9544f6418a5cc05002f62c631f47402baf4b43438a5cc0bb140d08631f4740
  bbox:
  - -114.1606024
  - 46.2449144
  - -114.1602637
  - 46.2453412
  index_anchor_offset_m: 4.45
---

# 78001690 — Daly, Marcus, Memorial Hospital

211 S. 4th St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `98a9bfa9-f18f-4f58-89ad-d46c96b7bab7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001690.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two-story structure on elevated basement
- The building, 151 ft. by 43 ft., faces east
- built of Lewistown red rug-faced brick in slightly varigated colors and rests on a basement of cream-colored, smooth pressed brick. Quoins are of this latter brick, also
- neo-colonial style composition has a large central portico on the east with a triangular pediment having a single central circular window in the wooden tympanum
- pediment is supported by four pressed steel Corinthian columns, 23 feet high. The porch, its abutment, and the steps are of Montana granite
- At the ends of the building on the front, there are slightly projecting wings, each capped with a triangular-pediment having a semi-circular fan window in the center

## Gaps

- East elevation documented by 3 photos; west/north/south fenestration inferred from text (ambulance entry, laundry projection) and regular bays, labeled inference.
- Footprint NW projection (west of north wing) is larger than the text's basement laundry projection alone suggests; modeled full-height as footprint shows, flagged as footprint-vs-text mismatch.
- Overture height 6.94 m rejected; heights inferred from 23-ft columns + photo proportions. Green roof from text (photos B/W).
- Ridge railing, light standards, wrought-iron railings simplified/omitted at model scale; solarium grid simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
