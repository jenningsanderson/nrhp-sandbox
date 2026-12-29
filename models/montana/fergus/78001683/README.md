---
nrhp_ref: '78001683'
nrhp_refs_all:
- '78001683'
name: St. James Episcopal Church and Parish House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 502 W. Montana St.
gers_id: 530837f4-9909-475c-9491-9f3498ab1a6f
status: finished
publishable: true
held_reason: null
lon: -109.4316203
lat: 47.0663485
eave_height_m: 4.55
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001683
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: GERS/OSM polygon is one rotated building ~9.9x17.1m (church envelope with
    east-transept step); parish house is not in polygon. Parish house modeled SW along street outside
    polygon per S7/photo, not fabricated to fit.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001683.py
model_file: models/montana/fergus/models-by-gers/530837f4-9909-475c-9491-9f3498ab1a6f.gltf
index: models/montana/fergus/index.yaml
---

# 78001683 — St. James Episcopal Church and Parish House

502 W. Montana St., Lewistown, Fergus County, Montana.

Status **finished**. GERS `530837f4-9909-475c-9491-9f3498ab1a6f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001683.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story stone church
- parish house completed in 1915 is situated immediately west
- projecting vestibule centrally located on the front or south end of the nave
- east transept has a low bell tower, square in plan with a pyramidal roof
- doors are painted a rustic red color
- Oval shaped stained glass windows are located high in the gable ends

## Footprint mismatch

MAJOR: GERS/OSM polygon is one rotated building ~9.9x17.1m (church envelope with east-transept step); parish house is not in polygon. Parish house modeled SW along street outside polygon per S7/photo, not fabricated to fit.

## Gaps

- Parish house position/size outside GERS polygon is evidence-based estimate (immediately west, photo p.1), not footprint-rooted
- Ivy cover in photos obscures some windows; west transept no openings per S7
- Oval gable windows modeled as discs
- Stained-glass/door color shared accent material (rustic red)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
