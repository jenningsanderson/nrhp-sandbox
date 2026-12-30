---
nrhp_ref: '96001606'
nrhp_refs_all:
- '96001606'
name: Wilson House
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 114 Adams St.
gers_id: 067a5879-72c6-4f30-9614-d8a964930f6b
status: finished
publishable: true
held_reason: null
lon: -114.47219077777777
lat: 47.001302088888885
eave_height_m: 4.72
total_height_m: 7.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001606
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Major: OSM polygon 10.8m E-W x 18.6m N-S with NE projection, far deeper than square-massed
    nomination house; detached garage in photo is west and not in footprint. Main house modeled on south
    10.8x9.8m, north ell + NE wing as plain lower later additions filling footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96001606.py
model_file: models/montana/mineral/models-by-gers/067a5879-72c6-4f30-9614-d8a964930f6b.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.47219077777777
  lat: 47.001302088888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000008907944d399e5cc0f04861832a804740e30ade46399e5cc0c803368c278047401fd03efb369e5cc02d3f7095278047400eaa6807379e5cc0adc32c0f2d8047405afc5c23389e5cc03046240a2d80474007fe0120389e5cc049bc3c9d2b8047404860bd9b389e5cc01f3d8f9b2b8047408a213999389e5cc0af87e5852a8047408907944d399e5cc0f04861832a804740
  bbox:
  - -114.4722475
  - 47.0012069
  - -114.4721058
  - 47.0013751
  index_anchor_offset_m: 5.56
---

# 96001606 — Wilson House

114 Adams St., Alberton, Mineral County, Montana.

Status **finished**. GERS `067a5879-72c6-4f30-9614-d8a964930f6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001606.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2 story Craftsman style residence
- square massing with a gable roof parallelling the street, a recessed corner porch and a central hipped dormer
- porch occupies the southwest corner and is supported by a square corner post and a solid apron
- double hung, 1-over-1 windows placed singly on the first floor and paired in the dormer
- moderately pitched, gable roof features braced, projecting eaves
- single interior brick chimney rises from the building

## Footprint mismatch

Major: OSM polygon 10.8m E-W x 18.6m N-S with NE projection, far deeper than square-massed nomination house; detached garage in photo is west and not in footprint. Main house modeled on south 10.8x9.8m, north ell + NE wing as plain lower later additions filling footprint.

## Gaps

- Photos p.2 caption is NPS BAD PAGE placeholder; only p.1 exterior available
- Footprint 18.6m deep with NE projection vs square-massed nomination house; north ell/wing modeled as plain later additions
- Dormer centred-east per photo vs central per text
- Clapboard colour inferred light from B/W photo; rear fenestration inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
