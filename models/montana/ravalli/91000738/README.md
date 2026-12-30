---
nrhp_ref: '91000738'
nrhp_refs_all:
- '91000738'
name: First State Bank, Dowling and Emhoff Buildings
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 300--304, 306--308 Main St.
gers_id: 1e227924-16aa-45a2-a995-fe285f5d93a3
status: finished
publishable: true
held_reason: null
lon: -114.09315102000001
lat: 46.50968624
eave_height_m: 5.37
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000738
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
source_script: pipeline/manual/91000738.py
model_file: models/montana/ravalli/models-by-gers/1e227924-16aa-45a2-a995-fe285f5d93a3.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09315102000001
  lat: 46.50968624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000a000000216239f8f8855cc09dcc8987414147403354c554fa855cc00289810937414740e2282fe8f3855cc0c7d22c75354147405a76d20cf3855cc0b207a40e3c41474089af1b5bf4855cc0ac5ed9603c414740c53d963ef4855cc06ab1ca3b3d414740a6f33c13f5855cc07517cd6f3d41474006723f96f4855cc0e536d03241414740512e8d5ff8855cc002c00c2142414740216239f8f8855cc09dcc898741414740
  bbox:
  - -114.093404
  - 46.5094439
  - -114.0929596
  - 46.5098306
  index_anchor_offset_m: 13.21
---

# 91000738 — First State Bank, Dowling and Emhoff Buildings

300--304, 306--308 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1e227924-16aa-45a2-a995-fe285f5d93a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000738.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- triad of connected matching buildings, constructed sequentially during the same year, and skillfully melded into a single facade
- first section, a two-story, two-part commercial block
- adjoining single-story, three-bay, enframed commercial block
- third southernmost section is a matching two-bay, enframed commercial block
- mass presents an "L" shaped facade, the foot of the "L" oriented north toward Third Street, and the leg west toward Main
- constructed from ashlar-faced cast concrete block laid in soldier courses, giving the appearance of rusticated stone

## Gaps

- Bank/store boundary along Main (u=6) inferred from photo p.1 proportions and bay counts; footprint gives no internal break, flagged.
- Rear (east) volume is footprint-deep (30 m from Main) including modern drive-up/freight/shed additions per text; modeled plain lower rear block, not historic facade detail.
- ML height 5.37 m rejected as mixed-height average; parapet heights inferred. Ashlar block light grey from B/W photo; exact tint unknown.
- Egg-and-dart capitals, olive wreaths (shown as discs), fluting simplified; modern aluminium storefronts shown as glazed bays in original openings.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
