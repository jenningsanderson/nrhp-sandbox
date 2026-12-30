---
nrhp_ref: '94000910'
nrhp_refs_all:
- '94000910'
name: Russell School
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 227 W. Nevada St.
gers_id: fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828
status: finished
publishable: true
held_reason: null
lon: -114.3206841409091
lat: 48.20577961818182
eave_height_m: 5.31
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000910
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint is the whole connected complex (87x74m bbox: 1939 original + 1950 corner
    rooms + 1955 east addition/gym), used as-is; separate north classroom building excluded by footprint.
    Entrance pavilion projects beyond footprint south edge as in photos.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000910.py
model_file: models/montana/flathead/models-by-gers/fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.3206841409091
  lat: 48.20577961818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000016000000d7d41e9b89945cc05738ee39551a484024c852358b945cc016bf29ac541a4840cb9992518a945cc05a643bdf4f1a48409686d0f789945cc078d90af54f1a4840491a379089945cc020c88b964d1a4840bc6e5ba585945cc03ddbfef04e1a48400391eae085945cc048838021501a4840b6dcf4c278945cc070946181541a48406d97ec8e7b945cc08615b886631a48406f4d15e783945cc028a325ea601a4840b702af3b82945cc05c8d9191581a48406bb6f2927f945cc067d9ee79591a4840c57421567f945cc0a3c9c518581a4840a382797e87945cc05133ff43551a48408b6ebda687945cc0ec0b3213561a4840394b242c85945cc002147e04591a4840c70270fd85945cc0653d10b45d1a4840ba48467389945cc05ed6c4025f1a4840ee2422fc8b945cc0842ee1d05b1a4840ee10b5238b945cc01b2e724f571a48407e2df9e989945cc0fd2e6ccd561a4840d7d41e9b89945cc05738ee39551a4840
  bbox:
  - -114.321044
  - 48.2054928
  - -114.3198707
  - 48.2061623
  index_anchor_offset_m: 44.0
---

# 94000910 — Russell School

227 W. Nevada St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000910.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- the one-story brick building
- plain cream colored brick surfaces relieved by horizontal lines and base of black vitrified brick
- The entrance is massive and clean cut with a contrasting refinement of detail in the chromium grill-work and electroliers
- trim and coping in light blue
- An addition was built onto the school in 1950
- In 1955 a larger addition was built on the east, with an attached gymnasium on its north

## Footprint mismatch

Footprint is the whole connected complex (87x74m bbox: 1939 original + 1950 corner rooms + 1955 east addition/gym), used as-is; separate north classroom building excluded by footprint. Entrance pavilion projects beyond footprint south edge as in photos.

## Gaps

- Separate small classroom building north of main building (text + photo p.17) is not in Overture footprint and not modeled
- Exact entrance position along south facade inferred from pp.1/11 sequence (west of glazed east wing); no plan in nomination
- Gymnasium extent split from east addition by photo proportion; interior split not documented
- North/rear fenestration regularized from p.15; unseen elevations inferred
- Light-blue trim rendered as pale coping/trim; chromium grill-work abstracted as dark transom geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
