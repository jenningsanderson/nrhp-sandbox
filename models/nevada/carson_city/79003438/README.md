---
nrhp_ref: 79003438
name: Sears--Ferris House
state: nevada
county: carson_city
city: Carson City
address: 311 W. Third St.
gers_id: 151df33c-fae1-4bdb-a95f-a3c605295349
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7693139375
lat: 39.162389825
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003438
anchor:
  lon: -119.7693139375
  lat: 39.162389825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f33ee99f3bf15dc0db2ad20ec9944340597a23a93bf15dc04a647a1dcc9443409f68684d3df15dc026eabb11cc944340cfec04453df15dc01615713ac99443407ba6f2d13df15dc02e573f36c9944340ab2a8fc93df15dc0e2c56757c694434071ed9f023bf15dc0d6bb896bc69443407709980a3bf15dc0c3e80313c9944340f33ee99f3bf15dc0db2ad20ec9944340
  bbox:
  - -119.7693982
  - 39.1623029
  - -119.7692267
  - 39.1624791
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003438 — Sears--Ferris House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Sears-Ferris House, 311 W Third. NPS Text Section 7 (McKee 1972) + Photos viewed. 1.5-story, approx 60x60 ft, complex T plan offsets/projections, squared sandstone foundation, beveled siding corner boards, N front square distyle entrance porch in angle between front wall and large bay window, two unfluted Ionic columns + pilaster responds, dentilled entablature, balustraded railings, half-hipped porch roof, secondary porches W rear + E re-entrant, three brick chimneys at/near ridge, main N door diamond pressed glass.

## Match decision

Top score 35.3 (>=34), dist 4.7 m, margin 10.5. Accepted; footprint 224 m2 vs 60x60 ft T (projections).
Anchor = footprint ring vertex-mean (-119.7693139375, 39.162389825),
never the NRHP point [-119.76945065499996, 39.16229800100007]. Footprint 223.8 m2,
dist 4.7 m, score 35.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Massing re-locked to footprint T (S bar + N wing); large arched bay on E half of N front, square distyle porch in re-entrant angle W of bay (2 Ionic columns r=0.24, pilaster responds, dentilled entablature, balustrade, half-hip roof), W-rear + E-re-entrant secondary porches, full regular window rhythm + S dormers.

Heights: eave 4.8 m, total 8.0 m. Eave 4.8 m / ridge 8.0 m 1.5-story steep roof photo proportion; Overture 5.46 m ML between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 79003438 Sears--Ferris House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Complex T-plan projections, large N bay and distyle Ionic entrance porch in re-entrant angle are not legible; openings sparse vs photo.
footprintProblem: wrong-shape

## Assessment
1.5-story beveled-siding mass, steep roof and three ridge chimneys present; 224 m2 vs 60x60 ft T plan.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Build N bay + square porch with Ionic columns/dentilled entablature/balustrade, add secondary porches and window rhythm.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Massing re-locked to footprint T (S bar + N wing); large arched bay on E half of N front, square distyle porch in re-entrant angle W of bay (2 Ionic columns r=0.24, pilaster responds, dentilled entablature, balustrade, half-hip roof), W-rear + E-re-entrant secondary porches, full regular window rhythm + S dormers.
Regression/detail check vs stage-3 render: openings remain regular
rectangles/arches in documented bay rhythm, no overlapping irregular
windows added; silhouette features checked against Section 7/photos
above; complexity added only where judge fix instructions/evidence
call for it. Candidate = rounds/stage-5.gltf, pending independent
re-judge; no new scores claimed.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: T-plan re-locked with N bay and distyle Ionic porch in re-entrant angle, but neither is legible in the stage-5 render, openings remain sparse, and added S dormers are not in the evidence summary (regression).
footprintProblem: wrong-shape

Assessment: 1.5-story beveled-siding mass, steep roofs, three ridge chimneys and secondary porches present; 224 m2 vs 60x60 ft T plan.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
