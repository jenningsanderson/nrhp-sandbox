---
nrhp_ref: '70000366'
nrhp_refs_all:
- '70000366'
name: Clark, W. A., Mansion
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 219 W. Granite
gers_id: 080d6f69-f7cd-4be4-acc1-b941b1ecd581
status: finished
publishable: true
held_reason: null
lon: -112.5402444
lat: 46.0144645
eave_height_m: 5.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000366
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint is the irregular OSM polygon (22x32m incl. 1917 north rear addition,
    east bay and SW chamfered corner bay) and was used as-is; the 8.7m-wide SW chamfer drives a broader
    corner bay than the photo suggests. Height mismatch: manifest area-default 5.0/8.2m rejected for a
    3-story mansion; eave 11.0m/total 17.0m by photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/70000366.py
model_file: models/montana/silver_bow/models-by-gers/080d6f69-f7cd-4be4-acc1-b941b1ecd581.gltf
index: models/montana/silver_bow/index.yaml
---

# 70000366 — Clark, W. A., Mansion

219 W. Granite, Butte, Silver Bow County, Montana.

Status **finished**. GERS `080d6f69-f7cd-4be4-acc1-b941b1ecd581`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/70000366.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The impressive three-story brick structure accented by white stone trim
- The house is red brick with white sandstone trim
- The cornice is Montana brownstone and bas relief panels are terra cotta
- The roof is slate with an iron railing around the top
- addition constructed in 1917... at the rear of the house
- 219 West Granite at corner of Idaho

## Footprint mismatch

Footprint is the irregular OSM polygon (22x32m incl. 1917 north rear addition, east bay and SW chamfered corner bay) and was used as-is; the 8.7m-wide SW chamfer drives a broader corner bay than the photo suggests. Height mismatch: manifest area-default 5.0/8.2m rejected for a 3-story mansion; eave 11.0m/total 17.0m by photo proportion.

## Gaps

- Only one exterior nomination photo (p.1, view toward northeast); east/north/rear fenestration inferred
- Terra cotta bas-relief panels rendered as plain brick panels with trim dividers (no relief detail)
- Porphyry retaining walls/site terracing not modeled
- Plain brick neighbour at right of photo p.1 deliberately not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
