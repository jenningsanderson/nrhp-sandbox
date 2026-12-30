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
lon: -112.54024930666667
lat: 46.01446378666667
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
anchor:
  lon: -112.54024930666667
  lat: 46.01446378666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f000000cdf3966192225cc0886c7b16df014740c03fa54a94225cc058baccfade0147406d2a413594225cc042b28009dc014740015aa95695225cc0a1bab9f8db014740c686133d95225cc03e2fcb8dd801474078b81d1a96225cc0502a2b97d7014740a8cc28f194225cc016ea9f96d501474049b0822994225cc0bcfac275d6014740a257a8da93225cc0f8fe06edd5014740eb820bc391225cc0e6ef390bd6014740d35746d991225cc0fcf785fcd801474074aecd6b91225cc00e356502d901474021c77b7a91225cc00db963fbda0147404a438d4292225cc0e93ea5efda014740cdf3966192225cc0886c7b16df014740
  bbox:
  - -112.5404115
  - 46.0143307
  - -112.5401258
  - 46.0146206
  index_anchor_offset_m: 0.39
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
