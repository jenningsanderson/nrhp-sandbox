---
nrhp_ref: '86000685'
nrhp_refs_all:
- '86000685'
name: US Post Office--Livingston Main
state: montana
county: Park
county_slug: park
city: Livingston
address: 105 N. Second St.
gers_id: 775dedea-690e-478d-bc98-543f16dcb250
status: finished
publishable: true
held_reason: null
lon: -110.56166065555556
lat: 45.66086372222222
eave_height_m: 5.0
total_height_m: 15.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000685
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint (24.3x17.4m + rear loading projection to 19.9m, S rear corner
    recessed) fits text/photo massing well; loading-platform depth in polygon (2.5m) is shallower than
    text implies for the extended platform, modeled as polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000685.py
model_file: models/montana/park/models-by-gers/775dedea-690e-478d-bc98-543f16dcb250.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.56166065555556
  lat: 45.66086372222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000092b5fe1eea35bc0cb85cabf96d44640319e9cfcf1a35bc07aea47799cd44640294822eaf4a35bc0e736e15e99d44640654c6661f4a35bc07cb4386398d44640dc37adcaf4a35bc0292ca7f397d4464048ddcebef2a35bc0fccd1f2e94d4464001310917f2a35bc03d75f6df94d4464031146690f1a35bc025f1a8e793d44640092b5fe1eea35bc0cb85cabf96d44640
  bbox:
  - -110.5618234
  - 45.6607637
  - -110.5614551
  - 45.6610252
  index_anchor_offset_m: 3.38
---

# 86000685 — US Post Office--Livingston Main

105 N. Second St., Livingston, Park County, Montana.

Status **finished**. GERS `775dedea-690e-478d-bc98-543f16dcb250`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000685.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story structure with a metal-clad hipped roof which rises from behind a solid brick parapet
- Buff-colored brick trimmed with sandstone detailing
- Seven bays divide the symmetrically arranged facade
- Five bays divided by two-story engaged columns form the building's central section
- four half-round engaged sandstone columns (unfluted)
- Molded sandstone arches with pronounced scrolled keystones

## Footprint mismatch

Minor: footprint (24.3x17.4m + rear loading projection to 19.9m, S rear corner recessed) fits text/photo massing well; loading-platform depth in polygon (2.5m) is shallower than text implies for the extended platform, modeled as polygon.

## Gaps

- No Overture height; parapet 9.6m / hip 12.6m / cupola cap 15.1m are photo-proportion estimates (generic 5.0/8.2m rejected)
- Cupola not described in Section 7 text; modeled from photos pp.1,3 only, position approximate
- Scrolled keystones suggested by keystone blocks; diamond brick panels simplified
- Fire escape reduced to platform rails (ladder omitted after iteration 2 rendered as a dark slab)
- No frieze lettering modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
