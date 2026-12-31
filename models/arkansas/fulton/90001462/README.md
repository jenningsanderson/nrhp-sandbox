---
nrhp_ref: '90001462'
name: Morris, T. H., House
state: arkansas
county: fulton
city: Mammoth Spring
address: Jct. of 6th and Bethel Sts.
gers_id: ae7daf0b-a11a-4eca-8e6a-6cef5979436e
overture_version: 2
status: held
held_reason: 'identity held: see README match decision'
lon: -91.54395625
lat: 36.49447905
eave_height_m: 7.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001462
sculpt: sculpt.py
anchor:
  lon: -91.54395625
  lat: 36.49447905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000043c9e4d4cee256c0f0e7ca564d3f42405ff0c407d1e256c0af264f594d3f4240bf0f0709d1e256c0924726964a3f4240a13e13abd0e256c0fe874f954a3f424036fee9abd0e256c03aa63858493f42406d4892d6cee256c07b67b455493f424043c9e4d4cee256c0f0e7ca564d3f4240
  bbox:
  - -91.5440085
  - 36.4944255
  - -91.543874
  - 36.494548
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001462 — Morris, T. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Two-and-one-half story American Foursquare wood frame, weatherboard, cut-stone/brick foundation, hipped composition shingle roof, central hipped dormer 6 panes front + dormers east/west, single-story front porch across almost entire front flat roof balustrades deck+roof, 4 box columns + 2 pilasters, tall wood stair, entry off-centre east, 1/1 windows, west 1st-floor 77-pane leaded stained glass over fixed, 3-sided hipped bay west south, single-story hipped kitchen/lattice porch rear south + shed well-house, 2 brick chimneys (centre + rear exterior). Text PDF; Photos PDF not digitized.

## Match decision

Chosen GERS `ae7daf0b-a11a-4eca-8e6a-6cef5979436e` v2, score 19.3, dist 20.7 m,
area 153.8 m², sources OpenStreetMap, Microsoft ML Buildings. nearest score 19.3 dist 20.7m area 153.8m2 OSM+ML L-outline (main + rear ell notch SW) south of NRHP point at 6th/Bethel; rival ML rectangle 27.5m north - identity_held, nearest OSM form chosen.
Anchor = footprint ring vertex-mean (-91.54395625, 36.49447905), never the NRHP point
(-91.54379179699998, 36.49472269000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.1×13.5 m on footprint axes (u at 0°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 3.4): front (north) western window now modelled as large single-pane fixed below 77-pane leaded stained glass above (amber accent; regular sash dark), east stair stained glass retained in accent, rear ell grouped pair added. Awaiting separate re-judge.

Eave 7.8m/total 10.2m 2.5 storeys + hip roof; ML height 5.8m disregarded. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 90001462 Morris, T. H., House

Scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Documented west 77-pane leaded stained-glass window is not modelled as such (a small stair window is placed east instead), and side/rear opening rhythm is sparse against the Foursquare description.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text, Photos PDF not digitized. Two-and-one-half-storey hipped block, front porch across front with flat roof, four box columns, deck+roof balustrades, off-centre entry, central/east/west hipped dormers, west bay, rear hipped kitchen ell, centre and rear chimneys are present. Weatherboard rendered beige; west three-sided bay is boxy. Identity nearest OSM L-outline with rival rectangle north, flagged. Regression/detail: dormers/chimneys correct, windows regular, no signage; stained-glass location/detail is the loss.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: West three-sided bay remains boxy and weatherboard colour is beige inference; identity still nearest-with-rival-north, though footprint form fits main block + rear ell.
footprintProblem: none

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered; cache Section 7 confirms 77-pane leaded stained glass is the western window of the north/front elevation above a large fixed pane, now modelled there in amber accent with east stair stained glass retained and rear-ell grouped pair added. Hipped massing/dormers, front porch/balustrades, chimneys and regular 1/1 sash retained; no signage or unevidenced complexity added.
