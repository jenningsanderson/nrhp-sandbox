---
nrhp_ref: '11000844'
name: Carswell, Stuart Randall & Pricilla Kellogg, House
state: delaware
county: new_castle
city: Newark
address: 102 Briar Ln.
gers_id: 6da85b7d-12bc-4d8c-9d6e-aa2f160892e9
overture_version: 4
status: held
lon: -75.76930888
lat: 39.68764154
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000844
anchor:
  lon: -75.76930888
  lat: 39.68764154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007c3661b13cf152c09d21664007d84340e64240193ef152c08867093202d84340db4136da3bf152c053e4b5b700d84340713557723af152c0689e12c605d843407c3661b13cf152c09d21664007d84340
  bbox:
  - -75.7694152
  - 39.6875219
  - -75.7691923
  - 39.6877213
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000844 — Carswell, Stuart Randall & Pricilla Kellogg, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos 2,8 viewed (embedded in Text PDF; Photos PDF placeholder). 'two-story ... International Style ... white-painted stucco', 'ribbons of ... steel windows wrap around corners on both levels', 'one-story garage attached at northeast corner', 'one-story conservatory ... southern extremity', 'semi-octagonal prism ... projects from rear (west) facade', 'continuous parapet ... impression of a flat roof', 'brick chimney at center of roof', entry porches with low roof on lally columns, three-bay front (east).

Match decision: Top candidate chosen: score 38.3, dist 1.7 m, area 239.5 m2, plain ML rectangle 18.7x12.7 m merging main block, garage, conservatory and dining prism; internal split inferred from Sec.7/photo 2.
Identity confidence: moderate-confident (nearest footprint 1.7 m, form fits rectangle). Chosen GERS 6da85b7d-12bc-4d8c-9d6e-aa2f160892e9 v4,
score 38.3, dist 1.7 m, area 239.5 m2,
Overture height 6.220084190368652, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 1.7m']. NRHP point [-75.76935949999995, 39.68770675900004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.76930888, 39.68764154), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: 2-story white stucco International Style cube, parapet flat roof, ribbon windows, garage/conservatory/prism.
Heights: eave 6.2 m, total 7.0 m. Parapet 6.2 m (Overture height 6.22 m corroborates), chimney 7.0 m.
Footprint problem: ML rectangle merges all appendages; splits inferred.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (judge HELD, largest discrepancy)

Conservatory was a solid near-black block under a dark roof cap. It is now
white-framed and glass-dominated: full-height ribbon glazing on its south,
north and end faces, white parapet cap. Main block, garage and prism caps
changed from dark roof slabs to white parapet caps with a thin dark coping
band, matching the International Style palette in the photos. Related judge
items: east ribbons now on both levels and west ribbons wrap the corner at
the same heights/widths, preserving ribbon regularity. Footprint/anchor and
silhouette unchanged. Render checked vs nomination photos: glazed conservatory
and white parapet read correctly.

## Judge reviews

# Judge review — 11000844 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Conservatory is a solid near-black block and the roof a dark cap, vs the glazed conservatory and white parapet in the photos.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: two-story white cube, one-story garage, conservatory and rear semi-octagonal prism all present within the ML rectangle; parapet/flat roof form right in outline. Openings: wide ribbon windows both levels in regular bays, but they do not wrap corners as Section 7/photos emphasise, and east face lacks lower ribbons. Features: entry canopy on lally columns and prism present; conservatory glazing reduced to two small windows on a solid accent block. Materials: white stucco correct, but dark roof slab and black conservatory over-darken the International Style palette. Footprint: plain ML rectangle merging main block, garage, conservatory and prism; internal splits inferred. Identity confidence: moderate-confident (nearest footprint 1.7 m, rectangle/form fit; no name match).

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/4.0/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Rear semi-octagonal prism is a solid unglazed white wedge, versus the wide ribbon glazing wrapping it in Photos 5-6.
footprintProblem: merged
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 a171a658bd8451e1bac48ae10cadf0cc), rendered to judge-scratch-NR2/11000844.png and compared with nomination Photos 2, 5-6 and Section 7 in cache-NC4. The stage-5 fix addressed the prior largest discrepancy: the conservatory is now white-framed and glass-dominated with full-height glazing on south, north and end faces, and main/garage/prism caps are white parapets with a thin dark coping band instead of dark slabs. Massing 3.5: two-story white cube, one-story garage and conservatory, rear prism and parapet flat roof all present within the ML rectangle. Openings 3.0: ribbons now on both levels on east and west faces at matching heights, but they stop short of a true corner wrap, the prism is unglazed, and the sparse asymmetric facade of Photo 2 is over-regularised into repeated wide ribbons on the long faces — regularity added without evidence. Features 3.0: entry canopy on lally columns, chimney and conservatory present; the conservatory's deep dark fascia band in Photos 5-6 is reduced to thin coping, and prism glazing is missing. Materials 4.0: white stucco, dark glazing and dark coping match the International Style palette. Footprint 3.0: plain ML rectangle merging main block, garage, conservatory and prism, internal splits inferred, capping footprint fit. Identity confidence: moderate-confident (nearest footprint 1.7 m, rectangle/form fit the house; no name match).
