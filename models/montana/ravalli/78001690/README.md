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
lon: -114.1603949
lat: 46.2451571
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
