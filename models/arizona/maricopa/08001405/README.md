---
nrhp_ref: 08001405
name: Valley Field Riding and Polo Club
state: arizona
county: maricopa
city: Scottsdale
address: 2530 N. 64th St.
gers_id: f20e88fe-af49-4613-b927-3a4548526803
overture_version: 1
status: finished
held_reason: null
lon: -111.9456692
lat: 33.47477747
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001405
sculpt: sculpt.py
anchor:
  lon: -111.9456692
  lat: 33.47477747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000038a1100187fc5bc06ea7ad11c1bc4040b16d516683fc5bc06ea7ad11c1bc4040b16d516683fc5bc08333f8fbc5bc4040aa7ccf4884fc5bc08333f8fbc5bc4040aa7ccf4884fc5bc0ffec478ac8bc404039efffe384fc5bc0ffec478ac8bc404039efffe384fc5bc099f38c7dc9bc4040683f524486fc5bc099f38c7dc9bc4040683f524486fc5bc0ffec478ac8bc4040f7b182df86fc5bc0ffec478ac8bc4040f7b182df86fc5bc018b14f00c5bc4040c713419c87fc5bc018b14f00c5bc4040c713419c87fc5bc0499d8026c2bc404038a1100187fc5bc0499d8026c2bc404038a1100187fc5bc06ea7ad11c1bc4040
  bbox:
  - -111.945777
  - 33.474642
  - -111.94552
  - 33.474899
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001405 — Valley Field Riding and Polo Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1937 Pueblo Revival adobe clubhouse, single-story rectangular plan, 1ft adobe walls smooth plaster, flat roof on vigas/latillas with small overhang, 15ft walls/great hall, north entry originally double doors either side of large central stepped fireplace, small recessed wood casements with concrete sills/iron, 1966+1991 north dining additions, entrance reoriented east 1991. Text read; Photos PDF not digitized.

## Match decision

Chosen GERS `f20e88fe-af49-4613-b927-3a4548526803` v1, score 37.5, dist 2.5 m,
area 520.8 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 37.5.
score37.5 dist2.5m area520.8m2, margin 37.5; footprint stepped north additions match documented growth.
Anchor = footprint ring vertex-mean (-111.94566920, 33.47477747), never the NRHP point
(-111.94561586999998, 33.47461913800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): north double doors moved onto the stepped addition wall (v=13) either side of the central fireplace; concrete sills added south/east. No identity cap beyond judge scores.

Palette wall [0.78, 0.66, 0.52] / roof [0.7, 0.62, 0.52] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 4.6 m / total 5.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 08001405 Valley Field Riding and Polo Club (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF not digitized, text-only judgement.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: The two north doors at v=13 (x=-3.5 and x=6.5) float beyond the stepped north addition range (u -2 to 5), so the original entry/fireplace elevation has openings off the wall
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Single-story Pueblo Revival massing with stepped north additions, flat parapet roofs, 4.6 m walls matching the documented 15 ft great hall, viga ends on south/east, stepped central fireplace mass and east entry door are all present. Adobe stucco palette/TEXTURE (renderer-ignored) and pale flat roofs are correct. Small recessed casements are modelled as regular dark openings without concrete sills/iron detail.

## Regression + detail check

Regression/detail: vigas and fireplace are evidenced defining features; no unevidenced features. The floating north doors are a bbox-opening defect and the main reason openings score 3. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Small recessed casements still simplified (concrete sills added, iron detail absent) and vigas read weakly in render
footprintProblem: none

Critique + regression: Stage-5 fix verified: north double doors now sit on the stepped addition wall either side of the central stepped fireplace; no floating openings front or opposite. Single-story Pueblo Revival adobe massing, stepped north additions, flat parapet roofs, 15 ft great-hall walls and east entry match Section 7; adobe stucco palette/texture (renderer-ignored) and pale flat roofs correct. Regression: none vs stage 3 (same bbox, doors relocated, sills added); vigas/fireplace evidenced, no unevidenced features. Meets pass bar exactly: mean 3.50, none below 3, footprint 3.5.
