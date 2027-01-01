---
nrhp_ref: '01000534'
name: Notchaway Baptist Church and Cemetery
state: georgia
county: baker
city: Newton
address: Jct. of GA 91 and GA 253
gers_id: f55c323f-2ec8-49e6-9aaa-8d276ff9db0c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; sole candidate score 28.0 dist 12.0m, shape converges, unsure-match
  (final judge: publishable only with flag, explicitly no leaveOffMap)'
lon: -84.51737988
lat: 31.19150318
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000534
sculpt: sculpt.py
anchor:
  lon: -84.51737988
  lat: 31.19150318
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fcd9345b1e2155c02b71789cfd303f40212c19b61c2155c0c0023d79fd303f4015f428a61c2155c08ca2073e06313f4010de68111b2155c04ab3791c06313f4034411e0b1b2155c03df94f9209313f406e6aa0f91c2155c025e593ba09313f40500cdaf51c2155c024c5b6fb0b313f4062e75c401e2155c0e8363c180c313f40fcd9345b1e2155c02b71789cfd303f40
  bbox:
  - -84.5174778
  - 31.1913677
  - -84.5172756
  - 31.1915908
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; sole candidate score 28.0 dist 12.0m, shape converges,
    unsure-match (final judge: publishable only with flag, explicitly no leaveOffMap)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000534 — Notchaway Baptist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3.5/3/3/3.5/3 = 3.2 HELD (JUDGE.md, footprintProblem: unsure-match); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1896 one-story front-gable weatherboard church (Photos 2, 4 viewed): steep roof, overhanging eaves, wide cornice, brackets/modillions, 2/2 windows with shutters, two front doors with transoms, diamond gable vent, sign board, concrete-block foundation; 1960 east rear-ell and 1977 north rear addition, both lower with exposed rafter tails.

## Match decision

Only candidate GERS f55c323f-2ec8-49e6-9aaa-8d276ff9db0c v4, score 28.0, dist 12.0 m, area 279.4 m², Microsoft ML Buildings. Score is below 34 and match data carries no road evidence, so identity is flagged identity_held; chosen because it is the sole footprint at the GA 91/253 junction and its nave + east ell + north addition shape converges with the nomination plan. No duplicate GERS.
Anchor = footprint ring vertex-mean (-84.51737988, 31.19150318), never the NRHP point
(-84.51737224799996, 31.191259530000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.76×24.44 m frame (u at -1.4°), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, vents/signs as documented; lettering not modelled.
5. Fix (judge largest): true diamond gable vent (trim+dark diamond, was disc), dark shutters flanking all side/ell 2/2 windows, dark sign board removed and replaced by painted-on-white lettering dashes between the front doors (Photo 3).

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: painted lettering as dashes (not literal text); ell/rear roof forms inferred from Photos 2/4 (low hip / shed). Heights from photo proportion (steep nave roof), no Overture height used.
Mapillary not used — NPS text/photos were sufficient (Baker courthouse: NPS photos
not digitized, front checked against cached Wikimedia Commons photo).

## Judge reviews

Judge: j-ga8a (separate agent 4d8c10e9-246d-4a11-9f6c-244977e9944b, not sculptor). Evidence: nomination Section 7 text + cached Photos/montage in cache-ga8a (80004443: NPS photos not digitized, cached Wikimedia front photo) vs candidate.gltf render (pipeline/render_gltf_png.py) and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3/3.5/3 = 3.2
Verdict: HELD
Largest discrepancy: identity-defining diamond gable vent is a round disc and the original dark shutters are absent, while the painted-on-white church lettering is replaced by a dark sign board; front elevation therefore does not read as Photos 2-3.
footprintProblem: unsure-match

Critique: Steep front-gable nave, lower east ell and smaller rear addition give the right overall massing (Photos 4-6), and two transomed front doors, cornice/brackets, corner boards, steps and concrete-block foundation are present. Side 2/2 windows are regular but unshuttered, so the strong dark shutter rhythm in Photos 4-5 is lost. White weatherboard and dark asphalt roof are right; dark sign board is not. Ell hip roof is plausible but less clearly the low gabled form suggested by Photo 5. Match is sole candidate, score 28.0/dist 12.0m, shape converges, but identity_held remains: footprint fit 3 with unsure-match, publishable only with that flag (no leaveOffMap).
Regression/detail check: windows regular, no invented dormers/chimneys/spire; silhouette detail failure is vent shape (disc vs diamond), signage board, missing shutters. No complexity without evidence.

Final re-judge (stage-5): rj-ga8a (separate agent 41118e78-4e9e-4b76-a476-790d8516de42, not sculptor, not stage-3 judge). Evidence: nomination Section 7 text + Photos PDF viewed (cache-ga8a not found on disk; NPS Text/Photos PDFs re-fetched sequentially cache-first to /tmp/rj-ga8a/cache; 80004443 NPS photos not digitized, text-only, front per README's cached-Wikimedia description not re-viewed) vs candidate.gltf (=rounds/stage-5.gltf, byte-identical) render via pipeline/render_gltf_png.py, stage-3 render for regression, and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: stage-5 fix lands (true diamond gable vent, dark shutters on side/ell 2/2 windows, dark sign board gone for painted-on-white lettering dashes, Photos 2-5), but diamond/lettering read small/faint in render and the east ell hip still differs from the low gabled ell in Photo 5; identity_held footprint caps the mean below bar.
footprintProblem: unsure-match

Critique: Steep front-gable nave, lower east ell and smaller rear addition, two transomed front doors, cornice/brackets, corner boards, steps and concrete-block foundation all match Photos 2,4-7. Shutters restore the dark rhythm lost at stage 3. White weatherboard/dark roof correct. Match unchanged: sole candidate score 28.0/dist 12.0m, shape converges, footprint fit 3 with unsure-match, publishable only with that flag (no leaveOffMap).
Regression/detail check: stage-3->5 windows stay regular, no invented dormers/chimneys/spire; vent shape and signage defects fixed, no complexity without evidence. Improvement real but mean 3.4 < 3.5.
