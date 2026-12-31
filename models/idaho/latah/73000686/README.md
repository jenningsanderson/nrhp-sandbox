---
nrhp_ref: '73000686'
name: Moscow Post Office and Courthouse
state: idaho
county: latah
city: Moscow
address: Washington and 3rd Sts.
gers_id: 16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e
overture_version: 3
status: finished
held_reason: null
lon: -116.999690975
lat: 46.7326648
eave_height_m: 11.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000686
sculpt: sculpt.py
anchor:
  lon: -116.999690975
  lat: 46.7326648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004b0ff91df93f5dc07a443b5dcc5d4740cc54d2d4fc3f5dc003cc214ecc5d47406d1e87c1fc3f5dc0b4a95f8ec35d4740b638190bf93f5dc02b22799dc35d47404b0ff91df93f5dc07a443b5dcc5d4740
  bbox:
  - -116.9998066
  - 46.7325304
  - -116.9995754
  - 46.7327992
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000686 — Moscow Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

Beaux Arts three-story red brick, ivory terra cotta trim, ground story tall round-arched Palladian windows (eight-over-eight center, four-pane sidelights, fanlight), second six-over-six rectangular with terra cotta keystones, short attic story small windows between brick/terra-cotta panels under wide dentilled classical cornice, hipped roof, main entry central bay five-bay front up ten steps to granite porch, west three-bay doorway, raised basement grille openings. Photos from NW show five arched bays on long west face, three-bay north entry face, small rooftop structure.

## Match decision

Point-in-footprint score90, named Moscow City Hall (current use), 510m2 rectangle 17.3x29.5m matches three-story block. Chosen 16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e v3, score 90.0, dist 0.0 m,
area 510.5 m2. Anchor = footprint ring vertex-mean (-116.999690975, 46.7326648),
never the NRHP point (-116.99968961599996, 46.73256660700008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 11.2 m / total 13.6 m from nomination form, documented
dimensions and photo proportion. Wall [0.58, 0.26, 0.19, 1], roof [0.36, 0.34, 0.33, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Wide dentilled classical cornice absent and hipped roof dominates; Palladian sidelights/fanlights and granite entry porch not distinct
footprintProblem: none
