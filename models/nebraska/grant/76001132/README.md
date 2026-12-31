---
nrhp_ref: '76001132'
name: Hotel DeFair
state: nebraska
county: grant
city: Hyannis
address: NE 2 and Main St.
gers_id: 24d86e4b-06fc-4cfe-9e02-a95dafbe315e
overture_version: 3
status: finished
held_reason: null
lon: -101.7621289
lat: 42.00086635
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001132
sculpt: sculpt.py
anchor:
  lon: -101.7621289
  lat: 42.00086635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d03345bc37059c0b1ec38341b00454072a3c85ac37059c04abf33901d004540d4676215ca7059c009feb7921d0045409fc7cd15ca7059c06f2bbd361b0045403d03345bc37059c0b1ec38341b004540
  bbox:
  - -101.7623343
  - 42.0008302
  - -101.7619235
  - 42.0009025
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001132 — Hotel DeFair

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1898 Hotel DeFair/Hyannis Hotel, 2.5-story frame, French Second Empire mansard roof, Greek Revival corner pilasters/window frames; originally walkout balcony above full frontal (east) porch with molded columns/spindle railing (1912 photo); 1929 remodel enclosed front porch, stuccoed whole building, west addition. 1976 photo: stucco walls, enclosed east porch arcade with arched openings, mansard dormers along south, projecting HOTEL/LOUNGE/CAFE sign at SE corner, long block extending west. Modelled as 1929/1976 stucco form.

## Match decision

Chosen score 34.9, dist 5.1 m, OSM name 'Hyannis Hotel', floors 3, area 272.3 m2, 34.0x8.0 m long block with east front. Margin 7.5 over 459.4 m2 neighbour; name+form convergence.
Chosen GERS `24d86e4b-06fc-4cfe-9e02-a95dafbe315e` v3, score 34.9, dist 5.1 m,
area 272.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-101.76212890, 42.00086635), never the NRHP point
(-101.76239605199999, 42.000854580000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.0×8.0 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.4 m / total 10.6 m from nomination form, story count and
photo proportion. Wall [0.86, 0.8, 0.7, 1], roof [0.3, 0.28, 0.27, 1], accent [0.45, 0.3, 0.22, 1], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 76001132

Scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: mansard roof reads as a steep hip roof, especially over the lower west addition, and east upper facade has a single window versus the 1976 photo
footprintProblem: none

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + 1912/1976 photos; render-76001132.png. Modelled 1929/1976 stucco form, correctly not the 1912 open balcony.
Massing/roof: 2.5-story long block extending west, enclosed east porch; mansard approximated by hip roofs. Openings: regular eight-bay two-story rhythm N/S, three arched east porch openings. Features: mansard dormers S/N/E, corner pilasters, cornice, projecting HOTEL sign slab (lettering omitted), chimney. Materials: stucco palette correct for 1929 remodel. Footprint: OSM name 'Hyannis Hotel', 272.3 m2, score 34.9/margin 7.5 — name+form convergence, identity moderately confident.
Regression/detail: windows/dormers regular; sign silhouette present; no balcony regression to 1912 form.
