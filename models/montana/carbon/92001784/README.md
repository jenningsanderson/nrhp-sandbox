---
nrhp_ref: '92001784'
nrhp_refs_all:
- '92001784'
name: Greenblatt, Samuel, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 215 W. River St.
gers_id: a8e8ac50-4306-48b2-89f7-f5ea39acc5e4
status: finished
publishable: true
held_reason: null
lon: -108.9098831
lat: 45.3920789
eave_height_m: 6.66
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001784
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: ML footprint 11.6x13.1m used as outer envelope including front/rear porches;
    main-block/porch split is interpretation of text+photos. Height mismatch: Overture ML 6.66m rejected
    (mid-gambrel).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001784.py
model_file: models/montana/carbon/models-by-gers/a8e8ac50-4306-48b2-89f7-f5ea39acc5e4.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.9098831
  lat: 45.3920789
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/carbon-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000a603fe953a3a5bc088ad8f3d31b24640ff2b86063d3a5bc02e7c332031b24640b73709ef3c3a5bc03cac263e2db2464095af157e3a3a5bc095dd825b2db24640a603fe953a3a5bc088ad8f3d31b24640
  bbox:
  - -108.9099747
  - 45.3920057
  - -108.9098201
  - 45.3921277
  index_anchor_offset_m: 1.75
---

# 92001784 — Greenblatt, Samuel, House

215 W. River St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `a8e8ac50-4306-48b2-89f7-f5ea39acc5e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001784.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- house faces south onto W. River Street
- side-gambrel roof with an intersecting gambrel on front
- enclosed front porch on the south and an enclosed rear porch
- Clapboard siding covers the exterior walls
- Windows in a Palladian-inspired motif highlight the south gambrel end
- round window with trefoil tracery; the glazing has been replaced with boards

## Footprint mismatch

Minor: ML footprint 11.6x13.1m used as outer envelope including front/rear porches; main-block/porch split is interpretation of text+photos. Height mismatch: Overture ML 6.66m rejected (mid-gambrel).

## Gaps

- South front heavily tree-obscured in photo p.7; Palladian/trefoil placement from text, proportions estimated.
- West/north window counts inferred mirroring east photo p.3; rear porch form from text only.
- Heights by photo proportion: gambrel spring 3.5m, ridge 9.2m, chimney 10.3m; Overture ML height 6.66m is mid-gambrel, neither eave nor ridge, not used.
- Garage (photo p.5) and shed (p.9) are non-contributing per supplementary listing record; not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
