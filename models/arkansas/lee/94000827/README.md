---
nrhp_ref: '94000827'
name: Marianna Missouri--Pacific Depot
state: arkansas
county: lee
city: Marianna
address: Carolina St. S.
gers_id: cd91b32e-56ca-4a14-a7f3-164cf84027dc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.76104607
lat: 34.77081623
eave_height_m: 4.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000827
sculpt: sculpt.py
anchor:
  lon: -90.76104607
  lat: 34.77081623
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf488446b0b056c0c90c0a39a56241408a80f91ab8b056c0e75608abb1624140307777aeb9b056c0e8ecaefdae624140409f6ddab1b056c036e3d98aa2624140cf488446b0b056c0c90c0a39a5624140
  bbox:
  - -90.7613331
  - 34.7705854
  - -90.760759
  - 34.771047
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 2.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000827 — Marianna Missouri--Pacific Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1915 single-story brick Mediterranean/Italianate Missouri-Pacific depot, cruciform plan with telegrapher bay SW and projecting bay NE, hipped red clay tile roof, brick chimney NE slope, enclosed end porches with brick piers and vertical metal panels, 10-bay NE front, large wooden cargo door SE, Italianate brackets, concrete lintels/keystones. Section 7 read in full; text-led.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

cd91b32e score 104.8 point-in-footprint + name 'Mariana Depot', 764.4m2, 60.7x12.6m diagonal long depot plan, huge margin. Identity confident; length includes enclosed end porches.
Chosen GERS `cd91b32e-56ca-4a14-a7f3-164cf84027dc` v4, score 104.8, dist 0.0 m, area 764.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.76104607, 34.77081623), never the NRHP point (-90.76093801099995, 34.77068484700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.7×12.6 m frame (u at -43.9°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 4.3 m / total 6.6 m from story count and text/photo proportion.
Palette wall [0.55, 0.34, 0.26, 1] roof [0.62, 0.3, 0.2, 1] accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/94000827

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/2/4/4 = 3.4
Verdict: HELD
Largest discrepancy: projecting telegrapher/front bays are unroofed wall boxes and the enclosed end porches are solid cream accent boxes spanning the full width, flattening the cruciform silhouette
footprintProblem: none

Long single-story brick depot, hipped red clay tile roof, brackets, chimney on NE slope and cargo door match Section 7 and the confident name/point-in-footprint match (score 104.8). But NE front is not the documented ten bays exclusive of porches, bay projections lack roofs/fenestration hierarchy, and end-porch piers/metal panels are not distinguished. Windows regular, no stage regression. Identity: confident.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
