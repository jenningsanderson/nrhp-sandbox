---
nrhp_ref: '87002503'
nrhp_refs_all:
- '87002503'
name: US Post Office
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 221 N. Kendrick
gers_id: 68ed9a9f-f530-4e98-8a82-8e7417b7fbad
status: finished
publishable: true
held_reason: null
lon: -104.7137056
lat: 47.1066555
eave_height_m: 6.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002503
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/Microsoft-ML polygon is a stepped merged blob 41x30m in building
    axes (area ~864m2) extending SW and NW of the post office. Model is the 20.8x17.9m evidence rectangle
    rooted on the polygon front (17.9m, 5 bays) and NE side edges; SW side/rear faces lie inside the merged
    polygon and merged portions are left empty. Do not use polygon as building footprint without correction.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002503.py
model_file: models/montana/dawson/models-by-gers/68ed9a9f-f530-4e98-8a82-8e7417b7fbad.gltf
index: models/montana/dawson/index.yaml
---

# 87002503 — US Post Office

221 N. Kendrick, Glendive, Dawson County, Montana.

Status **finished**. GERS `68ed9a9f-f530-4e98-8a82-8e7417b7fbad`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- A rectangular, one-story, brick post office building with front hip roof and rear flat roof
- Front of building is divided into five bays, side of building into six bays
- entablature consisting of crown molding, frieze
- architrave with molding & broken pediment
- Windows are wood frame double hung 12/12, with flat arches with concrete keystones and concrete sills
- Decoration under eavas consists of fascia and dentils consisting of angled brick

## Footprint mismatch

MAJOR: Overture/Microsoft-ML polygon is a stepped merged blob 41x30m in building axes (area ~864m2) extending SW and NW of the post office. Model is the 20.8x17.9m evidence rectangle rooted on the polygon front (17.9m, 5 bays) and NE side edges; SW side/rear faces lie inside the merged polygon and merged portions are left empty. Do not use polygon as building footprint without correction.

## Gaps

- MAJOR footprint merge (see footprintMismatch); side depth 20.8m inferred from NE polygon edge, not surveyed.
- Heights by photo proportion (eave 5.4m, hip ridge 8.05m, chimney 9.4m); no Overture height.
- NE side fenestration mirrored from SW side photo; rear loading door position inferred from text/Sanborn note.
- Iron fence, flagpole, mailbox in photos not modeled (not building).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
