---
nrhp_ref: '80001100'
name: Jenkins County Courthouse
state: georgia
county: jenkins
city: Millen
address: Courthouse Sq.
gers_id: 8f75d155-9b95-4f8d-8f4b-66f272ef5b59
overture_version: 3
status: finished
held_reason: null
lon: -81.93909465
lat: 32.80431956
eave_height_m: 12.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001100
sculpt: sculpt.py
anchor:
  lon: -81.93909465
  lat: 32.80431956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000b000a60c1c7c54c005ae861ff76640405c131ca81d7c54c0ed6bb823f76640403ecc5eb61d7c54c0ae940acff0664040fef9111a1c7c54c0e41d96bcf0664040091bf9171c7c54c0f618f6c5ef664040d58338c5197c54c08bd8ccc6ef664040ab048bc3197c54c0ba9ee8baf066404000091e3a187c54c0911f3bb9f06640406b494739187c54c06cfb6882f26640408993a064177c54c001bb3f83f2664040f4d3c963177c54c041423976f566404000db0b16187c54c0d6011077f5664040949ae216187c54c0ed6bb823f766404094abb3b5197c54c06ae9c028f7664040e7a90eb9197c54c0abbea9fef76640402762b6091c7c54c0ce38680af8664040b000a60c1c7c54c005ae861ff7664040
  bbox:
  - -81.9393135
  - 32.8041923
  - -81.9389276
  - 32.8044446
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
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

# 80001100 — Jenkins County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 3/3/4/3/5 = 3.60 PASS.

## Evidence

Three-story Neoclassical brick courthouse facing west, tetrastyle entrance with plain fluted columns on high bases, unadorned entablature, pediment with lunette, one-story Ionic side-entrance porches, bracketed cornice, copper-colored domed clock tower with pedimented clocks and Blind Justice sculpture (scales missing) on lantern, double doors with fanlight transom, courtroom with six long windows per side. Photos PDF is a 1-page not-digitized placeholder; text-only, no Mapillary panoramas within 300 m.

## Match decision

Chosen GERS `8f75d155-9b95-4f8d-8f4b-66f272ef5b59` v3, score 130.0, dist 0.0 m,
area 807.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 130.0 point-in-footprint, name-sim 1.00 'Jenkins County Courthouse', dist 0.0 m, area 807.1 m2, margin 114.8 over library candidate. Footprint u -20.5..15.6, v -14.1..13.8 with west front, north/south side projections and east rear projection matches text. Identity confidence: high.
Anchor = footprint ring vertex-mean (-81.93909465, 32.80431956), never the NRHP point
(-81.93911147199998, 32.80435375800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs/statue
   as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 3/3/4/3/5 = 3.60 PASS. Largest discrepancy: solid side-entrance projections obscuring six long courtroom windows/side, oversized hip roof.
5. Fix (stage-5, = candidate): side projections replaced by open Ionic porches (floor slab + existing columns/entablature, doors moved to main wall) revealing courtroom windows; hip roof lowered/inset reduced. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 12.0 m / total 24.0 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.62, 0.42, 0.32, 1], ROOF [0.45, 0.38, 0.34, 1],
ACCENT [0.88, 0.85, 0.78, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama search returned no panoramas near this site and was not used — NPS
text/photos were the evidence (text-only where Photos PDF is a not-digitized
placeholder, noted above).

## Judge reviews

# Judge review — georgia/jenkins/80001100

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga13 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 3/3/4/3/5 = 3.60
Verdict: PASS
Largest discrepancy: one-story Ionic side-entrance porches are modelled as solid projections that obscure the six long courtroom windows per side, under an oversized plain hip roof
footprintProblem: none

Text-only evidence (Photos PDF not-digitized placeholder, no Mapillary within 300 m per README), judged against the thematic courthouse survey text. Three-story Neoclassical brick mass facing west, tetrastyle portico on high bases, pediment with lunette, bracketed cornice, domed clock tower with pedimented clock discs, lantern and Blind Justice figure (arms, no scales) are present in code/render. West and side bay rhythms are regular but inferred; courtroom windows are coded six per side yet partly hidden behind the solid side projections in render. Brick palette correct in spec; copper dome reads brown-grey, not distinctly copper. Footprint score 130, point-in-footprint, exact name, west front plus north/south/east projections match text.
Regression/detail check: windows regular per floor; silhouette detail is correctly a Blind Justice statue on a lantern, not a spire; no signage invented. Fix-round note: open the side porches (columns, no solid walls) to reveal courtroom windows.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga13 nomination text (text-only, Photos PDF not-digitized placeholder), rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 3/4/4/3/5 = 3.80
Verdict: PASS
Largest discrepancy: oversized plain hip roof still dominates the three-story mass and the copper dome reads brown-grey rather than distinctly copper
footprintProblem: none

Stage-5 fix verified: one-story Ionic side-entrance porches are now open (floor slab, columns, entablature, doors on main wall), revealing the six long courtroom windows per side, and the hip roof is lowered/inset reduced. Tetrastyle west portico on high bases, pediment lunette, bracketed cornice, domed clock tower with pedimented clocks, lantern and Blind Justice figure remain. Bay rhythms regular but inferred (text-only). Footprint score 130, point-in-footprint, exact name, projections match text.
Regression/detail check: windows regular per floor and no longer obscured; silhouette is correctly a Blind Justice statue on a lantern, not a spire; no signage invented.
