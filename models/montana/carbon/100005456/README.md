---
nrhp_ref: '100005456'
nrhp_refs_all:
- '100005456'
name: Sage Creek Ranger Station
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: Custer Gallatin NF, Sage Creek Guard Station Rd. 2223, Pryor Mts.
gers_id: f7f67866-252d-4927-86a9-334f62e96d54
status: finished
publishable: true
held_reason: null
lon: -108.5576231
lat: 45.2084555
eave_height_m: 5.0
total_height_m: 5.31
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005456
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor mismatch: ML L-shape 12.4x13.8m followed (south range + NE wing, NW notch),
    but polygon does not show the inset front porch between wing ends (photo); porch recessed into south
    face in model.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005456.py
model_file: models/montana/carbon/models-by-gers/f7f67866-252d-4927-86a9-334f62e96d54.gltf
index: models/montana/carbon/index.yaml
---

# 100005456 — Sage Creek Ranger Station

Custer Gallatin NF, Sage Creek Guard Station Rd. 2223, Pryor Mts., Bridger, Carbon County, Montana.

Status **finished**. GERS `f7f67866-252d-4927-86a9-334f62e96d54`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005456.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- cabin was built in 1892 to serve as a line cabin for horse and cattle operations before transitioning into the administrative office for the Pryor Mountain Ranger District in 1908 (Recreation.gov)
- character is still reminiscent of the 1920's when the north wing and kitchen area were added to the original squared shaped building (Recreation.gov)
- Recreation.gov photo: dark horizontal logs, white chinking/trim, low-pitch gable roofs, inset porch with white posts on concrete base, stovepipe chimney

## Footprint mismatch

Minor mismatch: ML L-shape 12.4x13.8m followed (south range + NE wing, NW notch), but polygon does not show the inset front porch between wing ends (photo); porch recessed into south face in model.

## Gaps

- NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked 2026-12-17 sequentially with 2s pauses); no nomination text/photos read. Federal property absent from Montana SHPO ArcGIS nomination layer.
- Evidence is Forest Service/Recreation.gov description + 1 Recreation.gov cabin photo; rear/north elevations inferred
- South range taken as original cabin + porch frontage, NE wing as 1920s north wing; wing assignment inferred from footprint L + text
- Heights by photo proportion: eave 2.9/ridge 4.7m; manifest area-default 5.0/7.14m rejected as too tall for single-story log cabin
- Modern ADA ramp omitted; outhouse in photo is a separate resource, not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
