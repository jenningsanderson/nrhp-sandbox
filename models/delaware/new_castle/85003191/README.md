---
nrhp_ref: '85003191'
name: Main Office of the New Castle Leather Company
state: delaware
county: new_castle
city: Wilmington
address: Eleventh and Poplar Sts.
gers_id: dcc265c2-1ece-47ff-8282-83d6ddd1efb7
overture_version: 1
status: finished
lon: -75.54345063333334
lat: 39.74483525
eave_height_m: 10.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003191
anchor:
  lon: -75.54345063333334
  lat: 39.74483525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b17a76afc9e252c0cd2ecece58df434057467e58cae252c01b7629bf56df43403bf7c374c6e252c0bd4b4e9253df4340a7689bd1c5e252c010fcb9b255df434053af5b04c6e252c0c244cda156df43401cec4d0cc9e252c0dec7d11c59df4340b17a76afc9e252c0cd2ecece58df4340
  bbox:
  - -75.5436002
  - 39.7447379
  - -75.5433239
  - 39.744907
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003191 — Main Office of the New Castle Leather Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"completed in 1917 for use as the Administration Building and Payroll Office"; "Spanish Colonial design, red tile mansard and flat roof"; "built on the corner of 11th and Poplar Streets"; "few alterations since its construction" (Sec.7). Photos pp.1 (1917),3,5,7 viewed: three stories, stucco, dark base, tall industrial sash, chamfered corner entrance, deep tile eaves.

Identity confidence: confident — exact Overture name + point-in-footprint. Chosen GERS dcc265c2-1ece-47ff-8282-83d6ddd1efb7 v1,
score 113.5, dist 0.0 m, area 230.2 m2,
Overture height None, sources ['OpenStreetMap'], name 'Main Office of the New Castle Leather Co.',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Main Office of the New Castle Leather Co.'"]. Top candidate was dcc265c2-1ece-47ff-8282-83d6ddd1efb7 score 113.5,
dist 0.0 m, area 230.2 m2, name 'Main Office of the New Castle Leather Co.'.
NRHP point [-75.54341653299997, 39.74477856100003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54345063333334, 39.74483525), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: Footprint prism, three-story stucco office, red-tile hip/mansard + flat cap, dark base, five-bay long facades, chamfer windows, east entrance.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 10.6 m, total 12.6 m. Three-story office eave 10.6/tile hip ridge 12.6 m from Photos pp.1,3,5,7; no Overture height.
Uncertainties: Entrance bay placement on east short facade vs chamfer corner (Photos pp.5,7) approximate; mansard modelled as hip; lettering/signage not modelled; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Stage 5 fix (HELD, judge 3.5, openings 2.5): entrance moved from the east
short facade into the chamfered corner bay with transom and steps
(Photos pp.1,5,7); long facade rebuilt as three wide industrial-sash bays
on the two lower floors below five small third-floor windows (Photo p.3),
same rhythm on the opposite long facade, wide window stacks on the short
facades; tile hip shallowed (ridge 12.6 -> 11.9, deeper eaves) with a low
flat roof cap (total 12.15 m).
Candidate = rounds/stage-5.gltf (cmp verified), render checked.

## Judge reviews

Final scores: 3.5/2.5/3.0/4.0/4.5 = 3.5
Verdict: HELD
Largest discrepancy: Entrance is placed on the east short facade and the long facade gets five regular bays on every floor, whereas photos show the door in the chamfered corner bay and three wide industrial-sash bays below five small third-floor windows.
footprintProblem: none

Separate critical judge NJ27; did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py to judge-scratch-NJ27 and compared with cache-NC27 Photos pp.1,3,5,7,9 and Section 7.
Justification: Massing/roof 3.5 — three-story chamfered-corner block is right, but the steep hip plus protruding flat-roof cap reads as a pyramid, not the shallow red-tile mansard/hip with deep eaves. Openings/bays 2.5 — bay count/rhythm and entrance bay contradict Photos pp.1,3; chamfer face has only upper windows and no door. Features 3.0 — dark base, floor bands, eave cornice and steps present; chamfered entrance, transom and wide multi-light sash subdivision missing. Materials/color 4.0 — palette WALL cream stucco [0.85,0.80,0.72], red tile roof [0.55,0.25,0.18] and dark base match Spanish Colonial description/photos. Footprint fit 4.5 — footprint prism with chamfered corner matches the named footprint closely. Mean reaches 3.5 but openings below 3 fail the pass bar.
Identity: confident — exact Overture name 'Main Office of the New Castle Leather Co.', point-in-footprint at Eleventh and Poplar; identity is secure, facade rhythm is not. This is a regularity error: uniform five-bay grid replaces the documented wide-bay/small-top-floor rhythm.

## Re-judge NR22 (stage 5)
Re-judge scores: 3.5/4.0/3.5/4.0/4.5 = 3.9
Verdict: PASS
Largest discrepancy: The red-tile roof still reads as a broad hip with the low flat-roof cap intersecting/poking through its slope, rather than a shallow mansard band under deep eaves in front of a flat roof.
footprintProblem: none

Independent re-judge NR22; did not sculpt or fix. Verified candidate.gltf byte-identical to rounds/stage-5.gltf (cmp), rendered candidate and stage-3 with pipeline/render_gltf_png.py, compared cache-NC27 Photos pp.1,3,5,7,9, Section 7, and prior JUDGE.md. Justification: Massing/roof 3.5 — three-story chamfered-corner block correct and tile hip shallowed (ridge 11.9 m, deeper eaves, low flat cap to 12.15 m), but hip-plus-cap geometry remains more pyramidal than the photos' mansard. Openings/bays 4.0 — prior defect fixed: entrance with transom and steps now in the chamfered corner bay, three wide industrial-sash bays on both lower floors below five small third-floor windows on the long facades, wide stacks on short facades; multi-light sash subdivision remains generic. Features 3.5 — dark base, floor bands, eave cornice, chamfer entrance/transom/steps present; revolving-door and copper-cornice detail not modelled. Materials/color 4.0 — scored from sculpt.py palette/texture, not the beige flat render: WALL cream stucco [0.85,0.80,0.72] texture stucco, red-tile ROOF [0.55,0.25,0.18], dark ACCENT base [0.18,0.20,0.22], matching the Spanish Colonial description and photos. Footprint fit 4.5 — footprint prism with chamfered corner matches the named footprint closely. Identity: confident — exact Overture name 'Main Office of the New Castle Leather Co.', point-in-footprint at Eleventh and Poplar. No regression vs stage 3; the uniform five-bay regularity error is corrected.
