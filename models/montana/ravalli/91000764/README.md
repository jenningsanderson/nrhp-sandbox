---
nrhp_ref: '91000764'
nrhp_refs_all:
- '91000764'
name: Stevensville Grade School--United Methodist Church
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 216 College St.
gers_id: 3bcc381b-ee91-4fba-bb78-b82fd64ab1d3
status: finished
publishable: true
held_reason: null
lon: -114.0898894
lat: 46.509955
eave_height_m: 5.66
total_height_m: 14.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000764
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 46.1x34.8m merges the church (west cluster, local v0..21.7:
    portico, ells, north wing, south wing, rear addition) with a large later hall to the east (v21.7..42.8).
    Only the church modeled, rooted on west-cluster outline; east hall portion left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000764.py
model_file: models/montana/ravalli/models-by-gers/3bcc381b-ee91-4fba-bb78-b82fd64ab1d3.gltf
index: models/montana/ravalli/index.yaml
---

# 91000764 — Stevensville Grade School--United Methodist Church

216 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3bcc381b-ee91-4fba-bb78-b82fd64ab1d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000764.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- originally a two-story, three-room, cross-shaped building
- two-story, fullypedimented portico was projected from the original gable
- Supported on tall Tuscan columns
- gabled pediment was ornamented with a central circular window
- octagonal cupola/bell tower was placed at the ridgeline on a square base
- cupola is surrounded by a square-posted balustrade; a weathervane is located atop a simple finial

## Footprint mismatch

MAJOR: Overture polygon 46.1x34.8m merges the church (west cluster, local v0..21.7: portico, ells, north wing, south wing, rear addition) with a large later hall to the east (v21.7..42.8). Only the church modeled, rooted on west-cluster outline; east hall portion left empty.

## Gaps

- Large east hall merged in footprint not modeled (see footprintMismatch).
- Block split (central/ells/north wing/south wing/rear addition) interpreted from detailed west-cluster footprint outline + text/photos; interior cross plan simplified.
- Heights by photo proportion (two tall stories, portico, cupola); manifest ML eave5.66/total13.0 noted, not used for eave.
- East dormer shed and fire-door stairs simplified from photo p.3/text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
