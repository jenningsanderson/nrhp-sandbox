---
nrhp_ref: '100001956'
name: Congdon, Stephen and Persis Hart Browne, House
state: arizona
county: pima
city: Tucson
address: 2928 N. Orlando St.
gers_id: be7f3dbd-0b55-422e-89fc-feec3962c2e9
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 33.3 nearest assumptive; Photos not digitized,
  text-only evidence'
lon: -110.88686183
lat: 32.26007124
eave_height_m: 3.4
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001956.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001956.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001956
sculpt: sculpt.py
anchor:
  lon: -110.88686183
  lat: 32.26007124
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a82ff081c2b85bc06688be164f214040a846f993c2b85bc00281cea44d2140400c5fbaa4c5b85bc097cadb114e21404077cdf5c7c5b85bc0f135ba394b2140403777aa32c2b85bc027350fbb4a2140402bb2e77cc2b85bc030ae02c6442140407fcd8305c1b85bc024480092442140409d1441f7c0b85bc024b891b24521404050638c59c0b85bc00643c29c452140409ebbb8e8bfb85bc007f64ebb4e214040a82ff081c2b85bc06688be164f214040
  bbox:
  - -110.8870716
  - 32.2599051
  - -110.8867132
  - 32.2602261
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 33.3 nearest assumptive; Photos
    not digitized, text-only evidence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001956 — Congdon, Stephen and Persis Hart Browne, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

1959 Arthur Brown Southern California/Arizona contemporary: L-plan, east wing N-S public, north wing E-W bedrooms, mortar-washed burnt-adobe wall planes alternating with floor-to-ceiling steel-sash window walls/sliding doors, low-slope heavy-timber roof deep overhangs, clerestory ribbon on south/west partial-height walls, deep recessed porches, small plastered true-adobe rooms SE corner. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `be7f3dbd-0b55-422e-89fc-feec3962c2e9` v2, score 33.3, dist 6.7 m,
area 616.0 m², sources OpenStreetMap, Microsoft ML Buildings. identity_held: score 33.3 (<34), dist 6.7m nearest, area 616.0m2; 140m2 candidate 17.4m south rejected as 2016 free-standing garage (16ft south per nomination); L-plan size/address convergence, assumptive nearest<=25m.
Second candidate: score 22.6, dist 17.4 m, area 140.0 m², GERS da9e531d-7f35-4871-b111-028729e92ca3.
Anchor = footprint ring vertex-mean (-110.88686183, 32.26007124), never the NRHP point
(-110.88694999999996, 32.26003900000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 30×30 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): burnt-adobe palette darkened to WALL [0.50,0.26,0.17] stucco texture (not pale beige; render tool ignores wall texture, judge to check texture/extras), pale low-slope roofs, dark timber fascia/beam-ends, panelized floor-to-ceiling glass, SE plastered true-adobe faces; identity_held unchanged; regression: L-plan/clerestories/porch retained.

Palette WALL=[0.50, 0.26, 0.17, 1]; ROOF=[0.80, 0.74, 0.63, 1]; ACCENT=[0.06, 0.09, 0.11, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 3.4 m / total 4.3 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100001956 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest match (score 33.3, 6.7 m); mortar-washed burnt adobe reads pale beige in render
footprintProblem: none

Critique: L-plan wings, deep-overhang low-slope roofs, floor-to-ceiling window walls and clerestory ribbons are coded with regular rhythm; recessed porch present, SE true-adobe rooms and heavy-timber expression weak. Footprint score capped for identity uncertainty despite size/address convergence and garage rejection.

Regression/detail check: Window walls regular, no invented dormers/chimneys/signage. Silhouette is correct L; material contrast adobe-vs-glass is the regression risk.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest match (score 33.3, 6.7 m) caps footprint despite garage rejection and size/address convergence
footprintProblem: none

Critique: L-plan, deep-overhang low-slope roofs, panelized floor-to-ceiling glass, clerestory ribbons and recessed porch read clearly; darkened burnt-adobe palette [0.50,0.26,0.17] credited from README (renderer texture-blind, walls render pale), SE plastered true-adobe faces and timber fascia present but subtle. Identity cap kept honest.

Regression check: Regression vs stage-3: L-plan/clerestories/porch retained, glass more regular; pale roof replacing stage-3 dark roof is a material-contrast risk, no invented dormers/chimneys/signage.
