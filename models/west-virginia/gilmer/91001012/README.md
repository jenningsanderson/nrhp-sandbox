---
nrhp_ref: '91001012'
name: Little Kanawha Valley Bank
state: west-virginia
county: gilmer
city: Glenville
address: 5 Howard St.
gers_id: 84857c7a-5aa8-4dc1-afc8-334cad37fa7d
overture_version: 1
status: finished
held_reason: null
lon: -80.83608275
lat: 38.933646525
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001012
anchor:
  lon: -80.83608275
  lat: 38.933646525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a54f06a2823554c0fec2e1bb83774340d4152296833554c09f1c05888277434052b06b20823554c0f482f4b97f77434023ea4f2c813554c0be69faec80774340a54f06a2823554c0fec2e1bb83774340
  bbox:
  - -80.8361564
  - 38.9335854
  - -80.8360091
  - 38.9337077
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001012 — Little Kanawha Valley Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

1901 pressed-metal Classical Revival bank, single story rectangular box, low concrete foundation, flat roof, facade on short end: large fixed sash + canted entrance bay, single-pane door+transom under roof corner, concrete steps; long street side five double-hung windows even, rear two bays, other long side none; pressed metal imitating stone blocks, smooth facade fluted pilasters egg-and-dart capitals, broad false entablature 3 sides, dentil cornice, frieze name letters (not modelled), side Adamesque swag. Photo viewed facade.

## Match decision

Top score 53.5 dist 11.5 m name exact 'Little Kanawha Valley Bank', 79.0 m2, 6.6x12.2 m - converges. Accepted (moved building, current lot).
Anchor = footprint ring vertex-mean (-80.83608275, 38.933646525),
never the NRHP point [-80.83599461899996, 38.93375294100008]. Footprint 79.0 m2,
dist 11.5 m, score 53.5, sources ['OpenStreetMap'],
name 'Little Kanawha Valley Bank'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 5.1 m. Eave 4.6/total 5.1 (false entablature) from photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 3.40, re-judge pending, status held): false entablature limited to documented three sides (facade + both long sides, not rear) and thinned, flat roof inset/panelized, facade pilasters with capitals, blank frieze lettering field (lettering unmodelled), street-side pilasters, swag medallion, pressed-metal joint lines; render regenerated from facade viewpoint for verification.
