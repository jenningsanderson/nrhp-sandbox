---
nrhp_ref: 83004087
name: Windmill Hill
state: new-hampshire
county: cheshire
city: Dublin
address: Windmill Hill Rd.
gers_id: de40a1ed-2a39-48d6-8512-014af86c8eff
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-9): ASSUMPTIVE identity_held: top candidate
  de40a1ed 266.0m2 dist20.7m score19.3, stepped/U footprint matching extended U plan;
  next defensible 50.7m small shed rejected. No name/address in Overture; identity_held
  flagged. Chosen GERS... footprint fit 3 (JUDGE, mean 3.2 HELD)'
lon: -72.03596075714286
lat: 42.88725732857143
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004087
sculpt: sculpt.py
anchor:
  lon: -72.03596075714286
  lat: 42.88725732857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000505260014c0252c0b407b53a947145404a3668f94b0252c02cb418e192714540b969d894500252c050d2b2a492714540b34de08c500252c0c87e164b91714540a2ce818a4f0252c080b8ab57917145407233dc804f0252c0ab3d91cc8f7145402ba1bb244e0252c075b405df8f714540debe58294e0252c0159227a490714540c1f000054d0252c08c0a41b3907145406df2a5014d0252c0a494c61e90714540276085a54b0252c0da4b6430907145407459f1b24b0252c0446cb070927145401c487254490252c0c71cba8f92714540ab025a5f490252c08ab6195d94714540505260014c0252c0b407b53a94714540
  bbox:
  - -72.0361683
  - 42.8872009
  - -72.0357257
  - 42.8873402
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-9): ASSUMPTIVE identity_held:
    top candidate de40a1ed 266.0m2 dist20.7m score19.3, stepped/U footprint matching
    extended U plan; next defensible 50.7m small shed rejected. No name/address in
    Overture; identity_held flagged. Chosen GERS... footprint fit 3 (JUDGE, mean 3.2
    HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004087 — Windmill Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1934 Thomas Byrd Epps 1.5-story shingle-covered Colonial farmhouse, extended U-shaped plan on hillside, 6/6 windows throughout, dormers on southeast, stone terrace on southeast enclosed by low stone wall. Photo 1 viewed: two shingled gabled wings projecting toward viewer, recessed center with two dormers and central door, stone terrace wall in front, pale roof.

## Match decision

ASSUMPTIVE identity_held: top candidate de40a1ed 266.0m2 dist20.7m score19.3, stepped/U footprint matching extended U plan; next defensible 50.7m small shed rejected. No name/address in Overture; identity_held flagged.
Chosen GERS `de40a1ed-2a39-48d6-8512-014af86c8eff` v4, score 19.3, dist 20.7 m, area 266.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.03596075714286, 42.88725732857143), never the NRHP point (-72.03548497399998, 42.88740220900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 0°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 4.4 m / total 7.6 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Compact U restored: central bar cut to wing extent and large northeast extension removed (chimney relocated to east wing); terrace/wall changed to stone grey with cap, roof darkened for shingle/roof contrast; rear windows added, dormers retained. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004087 Windmill Hill
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Compact U-plan is stretched into a long central bar plus large northeast extension; pull massing back to the photographed U and grey the stone terrace.
footprintProblem: unsure-match
Two projecting gabled wings, recessed centre door, two southeast dormers and stone terrace wall are present.
Overall sprawl is much larger and more linear than the compact hillside U in the photo, driven by filling the stepped footprint.
Terrace/wall uses pale accent instead of stone grey, and shingle walls/roof have weak contrast.
Identity assumptive at 20.7 m; U/stepped outline convergence helps, but extension placement remains unverified.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Projecting wings (eave 4.4 m, ridge 7.6 m) still dominate the recessed centre and total width remains sprawling vs the compact photographed U; lower wing eaves toward the central bar and tighten wing spacing.
footprintProblem: unsure-match
Removing the northeast extension and cutting the central bar to wing extent restores a legible U, and stone-grey terrace with cap plus darker roof fix the prior material points. Partial regression: wing roofs overscale the centre, offsetting plan gains; dormers/windows regular, no invented details. Improvement vs prior mean 3.0, still below bar; identity assumptive.
