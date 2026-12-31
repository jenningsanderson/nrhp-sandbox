---
nrhp_ref: 09000217
name: United States Post Office Nowata
state: oklahoma
county: nowata
city: Nowata
address: 109 N. Pine St.
gers_id: 6f9023be-4c5e-4f5d-a040-5b7fb8e2d829
overture_version: 4
status: finished
held_reason: null
lon: -95.63955153
lat: 36.70075818
eave_height_m: 5.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000217
sculpt: sculpt.py
anchor:
  lon: -95.63955153
  lat: 36.70075818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dfed30dcefe857c04e147c2eae5942404507c9a7ece857c0fae70e07ae5942400a34338eece857c033784e69b3594240560dc2dceee857c0632afd84b359424092b245d2eee857c0918ebcbdb5594240dfbf1eb8efe857c02049a4c8b5594240dfed30dcefe857c04e147c2eae594240
  bbox:
  - -95.6396399
  - 36.7006234
  - -95.6394382
  - 36.7008601
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000217 — United States Post Office Nowata

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1938-43 Art Deco single-story buff-brick post office, raised basement, square footprint except north loading dock; symmetrical east facade, central double-door entrance up ten steps flanked by two large 3x3 double-hung windows each side, three recessed gray concrete transportation panels above entrance/adjacent windows, concrete band encircling building, UNITED STATES POST OFFICE / NOWATA OKLAHOMA lettering above, continuous concrete coping, flat roof; north elevation three 6x6 windows + flat-roof loading dock. Photos: interior mural + exterior east/north views viewed.

## Match decision

Chosen GERS `6f9023be-4c5e-4f5d-a040-5b7fb8e2d829` v4, score 90.0, dist 0.0 m,
area 353.9 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, margin 67.1; L footprint = 18x18m square main block (south) + NW loading-dock extension, exactly as nomination describes.
Anchor = footprint ring vertex-mean (-95.63955153, 36.70075818), never the NRHP point
(-95.63954882999997, 36.70073258100007).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 5.2 m / total 5.6 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.72, 0.58, 0.42, 1] ROOF [0.45, 0.44, 0.42, 1]
ACCENT [0.18, 0.2, 0.24, 1] texture brick. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Judge reviews

# Judge review - 09000217 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: three recessed concrete transportation panels and lettering above entrance are absent/illegible
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Single-story flat-roof buff-brick block with raised entrance steps and loading-dock extension matches photos and L footprint (score 90, point-in). Facade rhythm present but large 3x3 windows read sparse/small in render; concrete band/coping weak. Regression/detail: windows regular, no invented dormers/chimneys; signage/panels are the missing silhouette detail.
