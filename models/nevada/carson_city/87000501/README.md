---
nrhp_ref: 87000501
name: Curry, Abraham, House
state: nevada
county: carson_city
city: Carson City
address: 406 N. Nevada St.
gers_id: d9750916-ed15-4082-8b7c-c8b95b9b24eb
overture_version: 2
status: finished
held_reason: null
lon: -119.76893175000001
lat: 39.165717650000005
eave_height_m: 5.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000501
anchor:
  lon: -119.76893175000001
  lat: 39.165717650000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4ffa61c38f15dc0e9e4565238954340c63c862238f15dc086730d3334954340df8d603e34f15dc0ce39782634954340cd50813834f15dc031abc14538954340b4ffa61c38f15dc0e9e4565238954340
  bbox:
  - -119.7690512
  - 39.165654
  - -119.7688123
  - 39.1657813
publishable: true
footprint_problem: reassigned-named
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
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000501 — Curry, Abraham, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Abraham Curry House, 406 N Nevada (c.1871). NPS Text Section 7 + Photos viewed. Single-story symmetrical masonry, sandstone foundation, hip roof, Georgian/Greek Revival vernacular, oriented E to Nevada, seven-bay, original rectangle approx 36x55 ft slightly projecting pavilions centre of two long walls, narrow 40 ft rear addition L-plan, sandstone (E coursed ashlar, other random), 4/4 double-hung sandstone lintels/sills, E entrance + concrete terrace across E, rear shed roof, five brick chimneys perimeter, wooden modillion cornice, 16 ft ceilings.

## Match decision

REASSIGNED: top 50dfb49a is St Peter's Church (duplicate GERS, kept by 78003215); chosen named d9750916 'Abraham Curry House' (287 m2, 20.6x14.1 m, 66.6 m from NRHP point) by name/address/size convergence. Flagged.
Anchor = footprint ring vertex-mean (-119.76893175000001, 39.165717650000005),
never the NRHP point [-119.76981966999995, 39.165802822000046]. Footprint 286.9 m2,
dist 21.1 m, score 18.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Abraham Curry House'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Seven-bay E facade restored: centre door + 3+3 regular 4/4 sash with sandstone lintels/sills and sash bars (no X read), N/S centre pavilions with hip caps, E concrete terrace + rails, modillion cornice all round, rear shed L lower/distinct. Reassigned-named flag kept.

Heights: eave 5.6 m, total 7.9 m. Eave 5.6 m (16 ft ceilings + cornice) / hip ridge 7.9 m; candidate Overture 5.10 m ML close to eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 87000501 Curry, Abraham, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Seven-bay E facade, projecting pavilions and concrete terrace are weak; windows irregular/X-textured, rear L addition merged.
footprintProblem: reassigned-named

## Assessment
Single-story sandstone hip-roof rectangle, five perimeter chimneys and named 287 m2 footprint converge with 36x55 ft + rear addition.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Restore seven-bay rhythm, centre pavilions, terrace, modillion cornice and rear shed L; keep reassigned-named flag.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Seven-bay E facade restored: centre door + 3+3 regular 4/4 sash with sandstone lintels/sills and sash bars (no X read), N/S centre pavilions with hip caps, E concrete terrace + rails, modillion cornice all round, rear shed L lower/distinct. Reassigned-named flag kept.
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

Re-Judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Seven-bay E facade, centre pavilions, terrace and modillion cornice restored; largest remaining discrepancy is the hip roof dominating the single-story masonry mass; reassigned named footprint flagged.
footprintProblem: reassigned-named

Assessment: Sandstone hip-roof rectangle, five perimeter chimneys, rear shed L and named 287 m2 footprint converge with 36x55 ft plus rear addition. Meets pass bar.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
