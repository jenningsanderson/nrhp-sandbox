---
nrhp_ref: '86002767'
nrhp_refs_all:
- '86002767'
name: Gem Saloon
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 808 Main St.
gers_id: c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f
status: finished
publishable: true
held_reason: null
lon: -115.3462804
lat: 47.594067
eave_height_m: 5.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002767
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 7.86x17.15m fits main block + rear addition in plan; rear 4.4m sculpted
    as the 1-story 1914 brick addition (split point inferred - polygon has no step). 1981 wood-frame SE-corner
    storage addition and rear shed in photo are not in polygon and not modeled.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002767.py
model_file: models/montana/sanders/models-by-gers/c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f.gltf
index: models/montana/sanders/index.yaml
---

# 86002767 — Gem Saloon

808 Main St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002767.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick building has a concrete foundation, a full basement, a roof of built-up composition, and a one-story attached brick addition built in 1914
- entryway is recessed and splits two display windows
- Separating the two stories is a band of wood coping
- Above it stands four doublehung windows. Above it there is a wood cornice, with a blocking course reaching the roof
- east side has a first floor door and a boarded-up second floor window
- west wall is common with FERKS Restaurant

## Footprint mismatch

Footprint 7.86x17.15m fits main block + rear addition in plan; rear 4.4m sculpted as the 1-story 1914 brick addition (split point inferred - polygon has no step). 1981 wood-frame SE-corner storage addition and rear shed in photo are not in polygon and not modeled.

## Gaps

- Parapet 7.9m by photo proportion vs 7.86m width; manifest 5.0m area-default rejected - flagged. Total 9.4m includes brick stack
- Main/addition depth split inferred; rear and west (common-wall) fenestration partly inferred from text
- Hanging sign blank, no lettering; 1981 wood addition not modeled (not in footprint)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
