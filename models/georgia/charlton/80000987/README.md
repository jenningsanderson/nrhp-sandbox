---
nrhp_ref: '80000987'
name: Charlton County Courthouse
state: georgia
county: charlton
city: Folkston
address: Off GA 40
gers_id: 393574ff-4291-4248-8c16-eae03f27b953
overture_version: 3
status: finished
held_reason: null
lon: -82.00487364
lat: 30.83190864
eave_height_m: 8.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000987
sculpt: sculpt.py
anchor:
  lon: -82.00487364
  lat: 30.83190864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a76e788b518054c0b37c5d86ffd43e40bedbbc71528054c05460b7befed43e40712a08d4518054c0a08cf161f6d43e40e2a0ce26518054c06922c731edd43e40f5c94054508054c02747a6e8edd43e40745655794c8054c07f9aa443f1d43e406732d2414d8054c05bcd3ae3fbd43e401af1aec44d8054c04059e7ce02d53e40a76e788b518054c0b37c5d86ffd43e40
  bbox:
  - -82.005032
  - 30.8317443
  - -82.0046676
  - 30.8320741
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 80000987 — Charlton County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

1928 two-story brick Neoclassical courthouse, rectangular box massing, central pedimented portico with paired Ionic columns in antis flanked by brick wings with stone quoins, architrave-moulded windows, stone balustrade front, brick parapet sides/rear, rear annex being added at nomination. Photo 1 (main facade facing south) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `393574ff-4291-4248-8c16-eae03f27b953` v3, score 64.9, dist 0.1 m,
area 859.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 64.9, dist 0.1m, exact name match, area 859.4m2 (incl. rear annex); margin 46.8 over Charlton County Annex candidate, rejected by name/distance. Identity confident.
Anchor = footprint ring vertex-mean (-82.00487364, 30.83190864), never the NRHP point
(-82.00498470099996, 30.831849330000068).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.2×30.6 m frame (u at 194.1°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank wings (26→22 m) and rear annex (20×13×5.5→16×12×4.6 m), advanced/widened pedimented portico (paired Ionic columns r0.40 at v=13.2, pediment 12.8 m wide, larger oculus), deepened brick to [0.42,0.20,0.16]; footprint/GERS unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 8.0 m / total 10.2 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `brick` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 80000987 (independent judge j-ga9, separate from sculptor)

Scores: 3/3.5/3/3/4 = 3.3
Verdict: HELD
Largest discrepancy: central pedimented portico is too narrow/shallow and recessed against an oversized flat-roofed box+rear annex; photo shows portico dominating the facade with paired Ionic columns in antis and narrow brick wings
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Text+Photo 1 (south facade) viewed; render compared. Two-story box, quoins, balustrade, architrave windows and paired columns are present and regular, but wings read too wide/deep, brick renders pale tan, annex mass rivals main block, and pediment/oculus are underscaled. Regression/detail: windows regular, no statue/spire confusion; signage none documented; chimneys/dormers none. Fix: widen/advance portico, strengthen brick color, reduce annex prominence.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3.5/3.5/3.5/3/4 = 3.5
Verdict: PASS
Largest discrepancy: brick still renders pale tan and the flat dark roof slab/annex remain heavy, though the portico now dominates as in Photo 1
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 fix verified vs stage-3: wings/annex shrunk, pedimented portico advanced/widened with paired Ionic columns in antis, larger oculus, quoins and architrave windows regular. Regression/detail: no unevidenced complexity; windows regular, no statue/spire confusion, no chimneys/dormers/signage documented. Identity confident (score 64.9, exact name).
