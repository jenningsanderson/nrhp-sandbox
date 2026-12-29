---
nrhp_ref: '86000062'
nrhp_refs_all:
- '86000062'
name: House at 618 West Janeaux
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 618 W. Janeaux
gers_id: c9084bf9-e6a3-4c4e-91d5-40b890476409
status: finished
publishable: true
held_reason: null
lon: -109.4293061
lat: 47.0624854
eave_height_m: 5.81
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000062
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint (OSM via Overture, join confidence low/provisional in manifest) is a
    rotated rectangle 8.9x10.0m; the L-shaped plan''s re-entrant corner is filled in the footprint. Model
    decomposes inside the footprint as SE gable leg + SW hip leg + enclosed porch in the re-entrant +
    clay-tile rear strip; leg split is interpretation of text+photo. HEIGHT: Overture ML 5.81m treated
    as gable-peak-ish, not…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000062.py
model_file: models/montana/fergus/models-by-gers/c9084bf9-e6a3-4c4e-91d5-40b890476409.gltf
index: models/montana/fergus/index.yaml
---

# 86000062 — House at 618 West Janeaux

618 W. Janeaux, Lewistown, Fergus County, Montana.

Status **finished**. GERS `c9084bf9-e6a3-4c4e-91d5-40b890476409`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- modest L-shaped cut stone residence
- hip roof on the southwest leg of the L
- intersecting gable roof on the southeast leg
- wood frame enclosed porch with a shed roof tucked into the re-entrant corner
- Roof covering is grey composition shingles
- porch has double hung 6/6 lites

## Footprint mismatch

Footprint (OSM via Overture, join confidence low/provisional in manifest) is a rotated rectangle 8.9x10.0m; the L-shaped plan's re-entrant corner is filled in the footprint. Model decomposes inside the footprint as SE gable leg + SW hip leg + enclosed porch in the re-entrant + clay-tile rear strip; leg split is interpretation of text+photo. HEIGHT: Overture ML 5.81m treated as gable-peak-ish, not eave; one-story eave 3.1m, gable 5.4m by photo proportion.

## Gaps

- Only one nomination photo (front oblique); side/rear fenestration inferred, shed dormer position on SW hip approximate
- Raised geometric mortar joints / rubble stone pattern not modeled beyond stone material texture
- Clay-tile rear addition modeled as a strip inside the footprint; real addition may protrude beyond the OSM rectangle
- Sandstone doorway infill on SE elevation represented by the large gable-front window; exact infill outline unclear in photo
- Raised lot, steps and trees in photo not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
