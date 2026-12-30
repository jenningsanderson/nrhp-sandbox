---
nrhp_ref: '91000754'
nrhp_refs_all:
- '91000754'
name: May, Louis, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 100 Church St.
gers_id: 3041311f-6e53-4cbd-91df-67b6b5186f8a
status: finished
publishable: true
held_reason: null
lon: -114.09109842000001
lat: 46.51227632
eave_height_m: 5.88
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000754
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 15.2x9.9m used as-is with front on west short end per photo captions;
    text calls front 'north elevation' - compass read rotated. Dormer bays/porch roof project slightly
    beyond front footprint edge. Eave 5.9 matches ML 5.88; peak 8.5 by photo proportion.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000754.py
model_file: models/montana/ravalli/models-by-gers/3041311f-6e53-4cbd-91df-67b6b5186f8a.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09109842000001
  lat: 46.51227632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000006ac3bc22d3855cc08513872293414740da2a7755d6855cc0ea341ce093414740a4fd0fb0d6855cc0ce27e1f8904147403596557dd3855cc0fec5223c904147406ac3bc22d3855cc08513872293414740
  bbox:
  - -114.0912285
  - 46.5122142
  - -114.0910117
  - 46.5123253
  index_anchor_offset_m: 1.81
---

# 91000754 — May, Louis, House

100 Church St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3041311f-6e53-4cbd-91df-67b6b5186f8a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000754.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, 2 1/2-story building built in the Craftsman style
- front-facing gable, with its Oriental style pagoda-like curved roof line is the dominant feature
- entire roof as well as all dormers are covered with wood shakes
- upper story is faced with wood shingle siding. The first story is sided with weatherboard
- daylight basement; the foundation is decorative, ashlar-faced concrete block
- two symmetrical gabled dormers

## Footprint mismatch

Footprint 15.2x9.9m used as-is with front on west short end per photo captions; text calls front 'north elevation' - compass read rotated. Dormer bays/porch roof project slightly beyond front footprint edge. Eave 5.9 matches ML 5.88; peak 8.5 by photo proportion.

## Gaps

- Roof massing is interpretation: front-block ridge along front with twin dormers + central pagoda gablet, rear-block ridge to east gable; text compass/elevation paragraphs are internally inconsistent (two 'north elevation' paragraphs) vs photo captions (west front, west+south).
- Pagoda curvature approximated with 2-stage flared dormer/gablet roofs, not true curve.
- Side bay/door positions approximate; north elevation not photographed.
- Colors inferred from B&W photos; garage not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
