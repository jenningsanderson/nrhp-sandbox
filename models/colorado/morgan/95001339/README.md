---
nrhp_ref: 95001339
name: Fort Morgan City Hall
state: colorado
county: morgan
city: Fort Morgan
address: 110 Main St.
gers_id: 199dc83d-af84-463c-803a-32ce2612591e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.80099296774193
lat: 40.2478678516129
eave_height_m: 9.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001339
sculpt: sculpt.py
anchor:
  lon: -103.80099296774193
  lat: 40.2478678516129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000a812affc43f359c09ba0979bb91f4440dd9b3aea43f359c0aafc21ecca1f444076db2a2d48f359c0925e2fa8ca1f444076db2a2d48f359c02771b1fdbf1f4440764e588748f359c01b0bafc9bf1f4440e793707c48f359c04049264cbd1f4440edf483ba48f359c0588bf447bd1f4440645694b748f359c0e78d93c2bc1f44404021f1e148f359c0bd0ee6c0bc1f44409f4033e348f359c0a6d24f38bb1f44407c9862b348f359c08e90813cbb1f4440043752b648f359c0f44185d9ba1f44408fe1b19f45f359c0c4bde8e1ba1f444048043e9a45f359c08450943ab71f444063f437fc49f359c06d0ec63eb71f4440a5b5b3f949f359c0c24cdbbfb21f44400e0f064342f359c0ec9d769db21f44402b6dcc4642f359c051a5660fb41f4440b5ccd88640f359c01beec8fdb31f444015d5117640f359c04074f7efb01f444024fa6b6839f359c0f31e679ab01f444012bd8c6239f359c0c74b9242b41f4440d1402c9b39f359c062105839b41f444066e9f98939f359c0da63d817bf1f4440e7bba5e63cf359c0da63d817bf1f44408ea152db3cf359c068435953b41f4440e53c08a63ff359c06e765a6db41f44405c9e18a33ff359c0467c2766bd1f4440cc33e5f942f359c016f88a6ebd1f4440cc33e5f942f359c09ba0979bb91f4440a812affc43f359c09ba0979bb91f4440
  bbox:
  - -103.8013907
  - 40.247577
  - -103.8003775
  - 40.2483802
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001339 — Fort Morgan City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged city-hall/fire-dept footprint 3569m2; modelled City Hall text dims. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Rectangular approx 43x108ft 2-story+basement red brick City Hall flat roof parapet, cut-stone foundation, pilasters 3-bay facade, recessed entry porch 7 stone steps, paired tall sash, 2nd half-round arches keystones. Photo1 viewed. Footprint merged w/ fire dept.

## Match decision

Chosen GERS `199dc83d-af84-463c-803a-32ce2612591e` v1, candidate #0, score 52.8, dist 1.8 m,
area 3568.7 m², name Fort Morgan Fire Department, sources ['OpenStreetMap'], evidence ['dist 1.8m', "name-sim 0.58 'Fort Morgan Fire Department'"].
Footprint problem: merged city-hall/fire-dept footprint 3569m2; modelled City Hall text dims.
Anchor = footprint ring vertex-mean (-103.80099296774193, 40.2478678516129), never the NRHP point [-103.80114492699994, 40.24782055900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.9×13.1 m block on footprint axes (u at 153.1°,
   front at +v), flat roof, eave 9.4 m / total 10.4 m.
2. Openings/features: 3 front bays, 2 floor(s), arch windows, central door;
   features: steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.28, 0.21, 1] roof [0.4, 0.38, 0.36, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 95001339 Fort Morgan City Hall

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2 (mean 2.90)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: pilastered 3-bay facade, recessed entry porch with 7 stone steps and half-round arch keystones weak; footprint merged with fire department
footprintProblem: too-big
