---
nrhp_ref: 85000480
name: Webster Congregational Church
state: new-hampshire
county: merrimack
city: Webster
address: Off NH 127 on Long St.
gers_id: c4efb5bd-3745-4ddd-aaab-0487911631ff
overture_version: 4
status: finished
held_reason: null
lon: -71.7158828
lat: 43.3299977
eave_height_m: 8.2
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000480
sculpt: sculpt.py
anchor:
  lon: -71.7158828
  lat: 43.3299977
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f94f9209d3ed51c09ebe54223faa4540772ff7c9d1ed51c0d6fd63213aaa45403df20703cfed51c04d4233993baa4540bf12a342d0ed51c080434d9940aa4540f94f9209d3ed51c09ebe54223faa4540
  bbox:
  - -71.7160057
  - 43.329899
  - -71.71576
  - 43.3300964
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000480 — Webster Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Two-story clapboard Federal church, asphalt gable roof, south gable facade: 3 fanlight doorways (center double door+sidelights+24-light fan), Palladian center window flanked by arched windows, pediment semielliptical window; sides 5 windows/floor 12/9; rear 4/floor, 2 brick chimneys, 2 small gable windows; 3-stage tower at front: clock stage with balustrade+urns, open belfry with elliptical arches, lantern with arched louvers, balustrade, dome, spire, ball+weathervane. Photo 1 front viewed.

## Match decision

Chosen c4efb5bd score28.6 dist11.4m area260.5m2 14.6x18.0m nearest <=25m, church-sized/form; rejected 2ded90ec 144.4m2 8.2x17.7m narrow (second contributing building/shed-like) at 14.6m. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-71.7158828, 43.3299977), never the NRHP point (-71.71614284799995, 43.33002568300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6x18.0 m frame (u at 19.8 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 8.2 m / total 22.0 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85000480 Webster Congregational Church
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Tower top is a pyramid plus cone; rebuild the documented dome with ball, tall spire, smaller ball and weathervane, with balustrades on all sides.
footprintProblem: unsure-match

Assumptive match is plausible but unproven: nearest church-sized 14.6x18.0m footprint at 11.4m, narrow 8.2m-wide candidate reasonably rejected as the second contributing building — footprint fit capped at 3.
South gable facade matches Section 7 and Photo 1: three fanlight doorways, Palladian centre window flanked by arched windows, semielliptical pediment window.
Sides five windows per floor, rear four per floor, two rear brick chimneys and clock stage with urn finials are present.
Belfry and lantern are solid-walled stages with arch decals rather than open columned stages; white clapboard/asphalt roof palette is right.
