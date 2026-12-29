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
lon: -114.4721766
lat: 47.0012527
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
