---
nrhp_ref: '87002496'
name: Mt. Zion Presbyterian Church
state: arkansas
county: lincoln
city: Relfs Bluff
address: AR 81
gers_id: 62e5e3db-95bf-41d0-a9ee-b9df761667b4
overture_version: 2
status: finished
held_reason: null
lon: -91.83861945
lat: 33.79219435
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002496
sculpt: sculpt.py
anchor:
  lon: -91.83861945
  lat: 33.79219435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f06e5c7a9f556c0425c397b67e54040240b98c0adf556c0003961c268e540408fbeee19aef556c031f77fc465e54040eab93b21aaf556c0731a587d64e540407f06e5c7a9f556c0425c397b67e54040
  bbox:
  - -91.8387513
  - 33.7921292
  - -91.8384876
  - 33.7922595
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 87002496 — Mt. Zion Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1925 one-story Craftsman/neoclassical church, weatherboard, brick foundation, metal high-pitched gable roof wide overhanging eaves/exposed rafters/brackets; west gable front recessed entry double doors, 2 free Tuscan columns + 2 engaged, arch motif above, narrow paired 6/6 windows with keystones flanking; N/S sides identical: slightly projecting central gabled bay trio (12/12 centre, 9/9 flanks), pair of 9/9 each side + single 9/9 at end; rear east two disused 5-panel doors; brick flues NW/SE. Photos in Text PDF viewed (front/sides/interior).

## Match decision

Chosen GERS `62e5e3db-95bf-41d0-a9ee-b9df761667b4` v2, score 62.0, dist 1.6 m,
area 234.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 62.0, dist 1.6m, name-sim 0.95 'Mount Zion Presbyterian Church', margin 62 over next; 22.8x10.3m rectangle fits rectangular plan. Identity high.
Anchor = footprint ring vertex-mean (-91.83861945, 33.79219435), never the NRHP point
(-91.83866474399997, 33.79213921000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.8×10.3 m on footprint axes (u at -10.9°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.

Eave 4.6m/total 7.4m from photo proportion, one tall storey + high-pitched roof; Overture height 4.1m not used as ridge. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 87002496 Mt. Zion Presbyterian Church

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Side elevations carry nine regular tall windows and shallow projecting-bay roofs, slightly busier/flatter than the documented trio-plus-pairs rhythm and photo proportions.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 + Text-PDF photos (front, both sides, entry, window detail) viewed. Render/code: one-storey weatherboard block, high-pitched metal gable with wide overhang, recessed west entry with two free columns/entablature/name band, paired narrow front windows, projecting central side bays, rear double doors, two brick flues, brackets. Colours near-white/grey metal match photos. Footprint name-similar, 22.8x10.3 m rectangle fits plan. Regression/detail: windows stay regular rectangles, chimneys correct, no invented dormers/signage beyond documented name band; projecting bays are present but read weakly in render.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.
