---
nrhp_ref: '86000372'
nrhp_refs_all:
- '86000372'
name: Two Medicine General Store
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: E shore of Two Medicine Lake
gers_id: b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a
status: finished
publishable: true
held_reason: null
lon: -113.3698731
lat: 48.4848738
eave_height_m: 7.85
total_height_m: 10.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000372
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture rectangle 33.6x15.9m (NNW-SSE) fits main rectangle; south double-porch
    depth and NE screened shed inside envelope are interpreted, roof/chimneys overhang polygon as in photos.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000372.py
model_file: models/montana/flathead/models-by-gers/b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a.gltf
index: models/montana/flathead/index.yaml
---

# 86000372 — Two Medicine General Store

E shore of Two Medicine Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story log building with double saddle notching, cement chinking, gable roof with slightly hipped gable ends, log purlins and rafters, and two shed dormers
- There are two stone chimneys and double covered porches on the south wall
- timber-supported porches with log railings, multilight windows with decorative wood trim, low-clipped gable roof, and massive stone chimney
- Exterior siding was applied over the west side logs in 1973

## Footprint mismatch

Minor: Overture rectangle 33.6x15.9m (NNW-SSE) fits main rectangle; south double-porch depth and NE screened shed inside envelope are interpreted, roof/chimneys overhang polygon as in photos.

## Gaps

- Overture ML height 7.85m lies between modelled eave 6.0m and ridge 9.9m; heights set by photo proportion (person/door at porch) and flagged
- Shed-dormer positions not specified in text; placed east-north and west-south per photos pp.3/11, skylights per text+pp.3,5
- Screened shed at NE corner and porch depth inside footprint envelope are interpretation
- Stone chimneys use light trim material (palette limit) with dark banding; actual stone is greyer
- Interior photos pp.17-27 viewed on contact sheet only; not modelled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
