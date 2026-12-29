---
nrhp_ref: 05001279
nrhp_refs_all:
- 05001279
name: Acme Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 109-111 N. Broadway
gers_id: a9430b02-c8d3-4e37-97e5-a7098ff91627
status: finished
publishable: true
held_reason: null
lon: -108.5058325
lat: 45.782634
eave_height_m: 6.5
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001279
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: 'Good overall fit: facade edge 15.9 m / depth 41.7 m vs text 50x140 ft (15.2x42.7
    m). Polygon NW step and small north notch (light-well/party-wall geometry) not followed; modeled as
    rectangle with recessed light-well panels on both long sides.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05001279.py
model_file: models/montana/yellowstone/models-by-gers/a9430b02-c8d3-4e37-97e5-a7098ff91627.gltf
index: models/montana/yellowstone/index.yaml
---

# 05001279 — Acme Building

109-111 N. Broadway, Billings, Yellowstone County, Montana.

Status **finished**. GERS `a9430b02-c8d3-4e37-97e5-a7098ff91627`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, three story commercial building, 50' wide by 140' deep
- roof gently slopes from front to back and has four skylight penetrations
- large array of photovoltaic solar energy panels, not visible from the street
- primary (west) elevation fronts North Broadway, brown and gold brick and cast stone
- retail storefronts flanking the centered main building entrance
- six evenly spaced one-over-one double hung windows; pilasters divide into three bays, outer half central width

## Footprint mismatch

Good overall fit: facade edge 15.9 m / depth 41.7 m vs text 50x140 ft (15.2x42.7 m). Polygon NW step and small north notch (light-well/party-wall geometry) not followed; modeled as rectangle with recessed light-well panels on both long sides.

## Gaps

- ACME parapet lettering omitted by rule: blank name panel
- Manifest 6.5 m area-default height rejected; cornice 11.6/parapet 12.9 m by photo proportion (3 tall stories)
- S7 window count internally inconsistent (six vs 4+2+2); modeled six evenly spaced per explicit count + photo p.1
- Light wells modeled as recessed panels on side walls, not true notches; side front/rear windows inferred
- PV array/skylights from text, not visible in street photos; placement approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
