---
nrhp_ref: '80001018'
name: Evans County Courthouse
state: georgia
county: evans
city: Claxton
address: Courthouse Sq.
gers_id: 37df87c7-1519-475c-bbaa-07830e1449b5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.90752659
lat: 32.16181924
eave_height_m: 8.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001018
sculpt: sculpt.py
anchor:
  lon: -81.90752659
  lat: 32.16181924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000042d36de4157a54c0196c8f83b7144040a1038184177a54c0012ac187b714404053211e89177a54c05191f936b31440402a04cd42167a54c0fe929e33b3144040bfc3a343167a54c0ece52d0db21440406dfc2e11147a54c046e97706b21440400eddec0f147a54c015037f53b3144040e5bf9bc9127a54c0c2042450b3144040268117c7127a54c0ea1b3d23b6144040bc74385f117a54c0971de21fb614404015788258117a54c05e06add1bc1440405a716028167a54c0abff18dfbc14404078cf262c167a54c06c64b213b914404096027745157a54c0ad252e11b9144040f521b946157a54c0434761cdb7144040787302e4157a54c06cc60ecfb714404042d36de4157a54c0196c8f83b7144040
  bbox:
  - -81.9076865
  - 32.1616829
  - -81.9073087
  - 32.1620139
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001018 — Evans County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

Evans County Courthouse (1923, J.J. Baldwin): two-story brick Neoclassical, rectangular box massing, central section projecting slightly forward/rearward flanked by wings, two-story pedimented portico with Tuscan columns and oculus, entry with entablature lintel/cartouche, continuous cornice above second floor, brick parapet, central cupola with projecting columns, clock and dome. Photos PDF NOT digitized: text-only evidence, no photo viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `37df87c7-1519-475c-bbaa-07830e1449b5` v4, score 90.0, dist 0.0 m,
area 955.7 m², sources Microsoft ML Buildings.
Score 90.0 point-in-footprint, dist 0.0m, area 955.7m2; margin 90. Identity confident; facade orientation assumed south front (no photo).
Anchor = footprint ring vertex-mean (-81.90752659, 32.16181924), never the NRHP point
(-81.90754015299996, 32.161785664000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.4×36.5 m frame (u at 179.6°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank box 32×26→26×20 m with projecting central section, enlarged two-story Tuscan portico (r0.42 columns, 13.2 m pediment, 1.7 m oculus) and clock cupola/dome (r3.35, total 14.2 m), deepened brick; still text-only/orientation assumed, footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 8.0 m / total 14.2 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `brick` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 80001018 (independent judge j-ga9, separate from sculptor)

Scores: 2.5/3/3/3/3 = 2.9
Verdict: HELD
Largest discrepancy: text-only model: 32x26 m near-square box with tiny cupola/portico versus documented central section, wings, two-story Tuscan portico with oculus, cornice/parapet and prominent clock cupola/dome; facade orientation assumed
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Photos PDF not digitized — judged text-only against Section 7, no photo viewed; render compared to description. Portico columns/pediment/oculus, cornice, parapet, cupola columns/clock/dome are coded but underscaled on an over-deep roof plane; brick renders pale. Identity confident (score 90, point-in-footprint) so footprintProblem none, fit only 3 for shape/orientation uncertainty. Regression/detail: windows regular; cupola silhouette (dome, not spire) too small, no dormers/signage documented.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3/3/3.5/3/3 = 3.1
Verdict: HELD
Largest discrepancy: text-only evidence with facade orientation assumed, and the deep near-square box with pale brick still underplays the documented wings/central section
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Photos PDF not digitized — re-judged text-only against Section 7. Stage-5 improvement vs stage-3: box shrunk with projecting central section, two-story Tuscan portico/oculus and clock cupola/dome enlarged (dome, not spire), cornice/parapet present. Regression/detail: windows regular, no dormers/signage documented. Identity confident (score 90, point-in-footprint); footprint fit capped at 3 by orientation/shape uncertainty.
