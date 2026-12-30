---
nrhp_ref: '86000885'
nrhp_refs_all:
- '86000885'
name: Baker and Lovering Store
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Main St.
gers_id: b4001dca-e04e-455d-9024-fdace2f53f4b
status: finished
publishable: true
held_reason: null
lon: -108.97019459999999
lat: 45.4848724
eave_height_m: 5.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000885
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
  footprint_mismatch: 'MAJOR: Overture rectangle 11.3x7.0m vs evidence two-lot building; photo width/height
    + car scale give ~14.4m front. Model is evidence 14.4x8.5m oriented to footprint axes (front long
    SSE side, axis 27deg), centred on footprint centroid, extending beyond footprint ends/sides. Manifest
    area-default height 5.0m low for false front; parapet 5.3/pediment 6.4 by photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000885.py
model_file: models/montana/carbon/models-by-gers/b4001dca-e04e-455d-9024-fdace2f53f4b.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.97019459999999
  lat: 45.4848724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000003561fbc9183e5bc0c24eb16a10be46401d39d219183e5bc02e39ee940ebe46401e87c1fc153e5bc06ff4311f10be464036afeaac163e5bc0030af5f411be46403561fbc9183e5bc0c24eb16a10be4640
  bbox:
  - -108.970263
  - 45.48482
  - -108.970092
  - 45.484923
  index_anchor_offset_m: 1.34
---

# 86000885 — Baker and Lovering Store

Main St., Joliet, Carbon County, Montana.

Status **finished**. GERS `b4001dca-e04e-455d-9024-fdace2f53f4b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000885.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- common bond, one story, brick structure has sandstone corner stones and a rubble stone foundation
- lower facade has a centered oblique recessed entrance with two doors and fixed windows in the angled walls
- lower facade is cladded with vertical paneling and has a row of three, rectangular fixed windows flanking the central entrance
- upper level has three recessed panels accentuated by the four symmetrical pilasters corbelled at their base
- parapet has a stepped pediment capped with dressed stone, which also caps the cornice
- solid common bond brick wall is visible on the south side elevation

## Footprint mismatch

MAJOR: Overture rectangle 11.3x7.0m vs evidence two-lot building; photo width/height + car scale give ~14.4m front. Model is evidence 14.4x8.5m oriented to footprint axes (front long SSE side, axis 27deg), centred on footprint centroid, extending beyond footprint ends/sides. Manifest area-default height 5.0m low for false front; parapet 5.3/pediment 6.4 by photo proportion.

## Gaps

- Front width/depth inferred from photo scale + two-lot text; no dimensioned plan
- Sign lettering not modeled (blank sign panels, partly merging with sill band in render)
- East side/rear detail inferred from text; photos show front + 1940 streetscape only
- Original transom glass survival unknown per nomination; not modeled as distinct feature

## Judge / review summary

_No judge/review summary recorded in index.yaml._
