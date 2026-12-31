---
nrhp_ref: 75000133
name: Chase, Salmon P., Birthplace
state: new-hampshire
county: sullivan
city: Cornish Flat
address: 8 mi. N of Claremont
gers_id: 5fe53ebe-1d0d-40e5-8915-21d0aa012c50
overture_version: 2
status: finished
lon: -72.386522785
lat: 43.455107875
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000133
sculpt: sculpt.py
anchor:
  lon: -72.386522785
  lat: 43.455107875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000001f8e6445c31852c0154bdb0940ba454073785270c21852c058d647f13bba45404007a74fbc1852c09e060c923eba4540c3ceb980bc1852c07acecc823fba4540e865b911bb1852c033c0aa1f40ba4540ee3c96e3ba1852c039b12c3d3fba45402ae8514cb91852c0275aa8eb3fba454042864490b91852c0b5b2333b41ba4540b960ba5ab81852c091f0bdbf41ba454001c864ccb81852c05a1943ef43ba454024f7cf2eba1852c01fa56d5743ba45406b025658ba1852c0fb3e1c2444ba4540e2d3f775bb1852c019fca2a943ba4540172f713fbb1852c03701e19e42ba454016b36f38bd1852c038ed73c641ba4540e129e44abd1852c06d00362042ba4540fdf49f35bf1852c07f29a84d41ba454051aedf02bf1852c0fd64315640ba45404ace2e84c11852c04bee0b433fba4540a94995cdc11852c0b5faeaaa40ba45401f8e6445c31852c0154bdb0940ba4540
  bbox:
  - -72.3869184
  - 43.4549543
  - -72.3862521
  - 43.4552045
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000133 — Chase, Salmon P., Birthplace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Colonial 2.5-storey frame house: front N-S portion 5 bays wide 2 deep, pilastered center bay + corner pilasters, slate gable roof, two red brick interior chimneys behind gable, 6/6 sash ornamental cornices first storey, 12/12 under gable ends; middle E-W portion also 2.5 storeys tar-paper gable, exterior east + north chimneys, 2/2 sash; rear 1.5-storey section. Photo: main block right, lower middle, long low barn/wing left, covered entry porch.

## Match decision
confident point-in-footprint score90 name 'Chase House Inn' 593.8m2 merged complex outline 53.8m long (house+middle+barn/wing); model three sections inside outline. Chosen GERS `5fe53ebe-1d0d-40e5-8915-21d0aa012c50` v2, score 90.0, dist 0.0 m, area 593.8 m2, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.386522785, 43.455107875), never the NRHP point (-72.38658996299995, 43.455070601000045).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 8 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 7.0 m / total 10.4 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 3.00): barn/wing reconnected to middle section (detached gap removed), middle raised to 2.5 storeys with second (north) and east exterior chimneys added, front pilasters (centre + corners) added, wall colour paled to clapboard in photo.
6. Fix (stage-6, re-judge HELD 3.40): removed extra middle-section interior chimney at u=-9 so middle carries only documented east+north exterior pair (main block keeps its two interior stacks); added regular 2/2 rear rhythm to middle section. Merged 593.8 m2 complex outline remains the footprint limit, noted honestly.

## Judge reviews

# Judge review — 75000133 Chase, Salmon P., Birthplace
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Reconnect/justify the detached low barn-wing and add the middle section's second exterior chimney and front pilasters.
footprintProblem: merged

Three-section composition (2.5-storey main, lower middle, low wing) follows photo and nomination; 5-bay main front with center door/porch is correct.
Wing is modelled detached with a gap, while evidence describes connected portions; middle section height/bays are compressed.
Only one middle chimney vs documented east+north exterior chimneys; pilastered center/corner bays absent.
Tan wall is lighter/warmer than the pale clapboard in photo; merged 593 m2 complex outline limits footprint fit.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Middle section carries three chimneys (extra interior stack at u=-9) vs documented east+north exterior pair; merged 593.8 m2 outline limits fit.
footprintProblem: merged
Barn/wing reconnected with no detached gap, middle raised to 2.5 storeys, east+north exterior chimneys and centre/corner pilasters added, wall paled.
Three-section composition and 5-bay main front now read correctly; middle/barn bay rhythms are partly inferred.
Improvement from prior mean 3.00, still below pass bar.

## Re-judge after stage 6
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Middle/barn bay rhythms and new middle rear rhythm are inferred, and the 593.8 m2 merged complex outline limits footprint precision.
footprintProblem: merged
Extra middle interior chimney removed, leaving documented east+north exterior pair plus main block's two interior stacks; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: detached-wing and single-middle-chimney defects are gone, three-section composition/pilasters/5-bay front read correctly, rear windows are regular unseen-elevation rhythm.
Improvement from stage-5 mean 3.40 to 3.60, PASS (mean >=3.5, none <3, footprint 3).
