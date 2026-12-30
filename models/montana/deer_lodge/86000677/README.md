---
nrhp_ref: '86000677'
nrhp_refs_all:
- '86000677'
name: US Post Office--Anaconda Main
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 218 Main St.
gers_id: dec4f9cc-1949-40e2-926a-000f5904da84
status: finished
publishable: true
held_reason: null
lon: -112.95362976666667
lat: 46.12866496666666
eave_height_m: 5.74
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000677
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000677.py
model_file: models/montana/deer_lodge/models-by-gers/dec4f9cc-1949-40e2-926a-000f5904da84.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95362976666667
  lat: 46.12866496666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000875e3585043d5cc07fa6b9707b104740f6ab4a6c083d5cc0377ef2c17c10474025ff3806093d5cc080f4a85379104740d772c2df0a3d5cc0f7240bf379104740d00e13680b3d5cc005696be97610474031aa5670093d5cc0ff7d213f76104740fbc10a010a3d5cc0e919b105731047407a652838063d5cc0c0fc5fbf71104740875e3585043d5cc07fa6b9707b104740
  bbox:
  - -112.9538212
  - 46.1284713
  - -112.9534009
  - 46.1288073
  index_anchor_offset_m: 0.57
---

# 86000677 — US Post Office--Anaconda Main

218 Main St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `dec4f9cc-1949-40e2-926a-000f5904da84`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000677.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story structure
- red brick faces the two story main section and flanking single story wings
- Seven bays divide the facade of the building's central section
- four fluted columns of colossal order
- copper-clad hipped roof covers the central section
- five central bays are recessed to form an entry portico

## Gaps

- Entablature 10.0m / hip 11.4m are photo-proportion estimates; Overture ML 5.74m is wing-parapet level only
- Ionic volutes/fluting suggested by capital slabs only; columns unfluted cylinders
- Wing flat roofs share copper-roof material color (single roof material)
- Portico cheek walls plain sandstone; carved entry surrounds simplified
- No frieze lettering modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
