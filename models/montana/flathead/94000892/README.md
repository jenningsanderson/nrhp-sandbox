---
nrhp_ref: '94000892'
nrhp_refs_all:
- '94000892'
name: Hotel Norden
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 24 First Ave. W.
gers_id: 96e86cf8-b3e4-4f03-95d8-db50e063e72c
status: finished
publishable: true
held_reason: null
lon: -114.31557335714287
lat: 48.19780492857143
eave_height_m: 3.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000892
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint (OSM via Overture) is an L in ENE/NNW coords (u[-20.4,15.9] v[-8.5,7.0]);
    decomposed as flat-roof front block + narrower rear gabled wing on the north side + one-story south
    addition filling the remainder. Split lines (front/rear at u=3.2, addition west end u=-7.9 from footprint
    notch) are interpretation of text+photos, not surveyed. HEIGHT: Overture num_floors=1 / manifest 3.2m
    rejecte…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000892.py
model_file: models/montana/flathead/models-by-gers/96e86cf8-b3e4-4f03-95d8-db50e063e72c.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31557335714287
  lat: 48.19780492857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000abf303b232945cc0c54840964f194840669e019a2d945cc0e8ead85251194840c5d1b0732e945cc0b0f380c35519484020d3da3436945cc082058b1e531948405cee27be35945cc09b3924b55019484010a26b1533945cc0a785819d51194840abf303b232945cc0c54840964f194840
  bbox:
  - -114.3158085
  - 48.1977413
  - -114.3152833
  - 48.1979298
  index_anchor_offset_m: 3.02
---

# 94000892 — Hotel Norden

24 First Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `96e86cf8-b3e4-4f03-95d8-db50e063e72c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000892.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- typical of two-story brick commercial buildings
- The front part of the building has a flat roof, and the long rear brick wing has a gabled roof
- small hipped dormers on the north and south of the rear wing
- rear gable end of the building has wood shingles
- two wooden exterior stairways on the rear of the building
- one-story brick addition was built on the south of the rear wing, adjoining the front wing

## Footprint mismatch

Footprint (OSM via Overture) is an L in ENE/NNW coords (u[-20.4,15.9] v[-8.5,7.0]); decomposed as flat-roof front block + narrower rear gabled wing on the north side + one-story south addition filling the remainder. Split lines (front/rear at u=3.2, addition west end u=-7.9 from footprint notch) are interpretation of text+photos, not surveyed. HEIGHT: Overture num_floors=1 / manifest 3.2m rejected as impossible for two stories; parapet 7.5m, rear ridge 8.7m by photo proportion vs 15.5m front width.

## Gaps

- Painted HOTEL NORDEN sign lettering abstracted as light panel with dark text lines; no lettering geometry, no photo texture
- Storefronts remodeled/infilled per text; modeled as plate glass + transom + fabric awnings from historic-photo description, exact modern infill not reproduced
- Rear-wing dormer count (2 per side) and side/rear window positions partly inferred; photos show north row and south dormer/stair
- Two-story kitchen addition to rear (1910-27, text) not separately distinguished from rear wing massing
- Interior/third-floor extent not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
