---
nrhp_ref: 79003440
name: Carson City Post Office
state: nevada
county: carson_city
city: Carson City
address: 401 N. Carson St.
gers_id: 499dcce5-42ac-497a-9b06-fda3dfde5209
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76651062222221
lat: 39.16620797777777
eave_height_m: 11.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003440.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003440.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003440
anchor:
  lon: -119.76651062222221
  lat: 39.16620797777777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008073902111f15dc0f26904d149954340df92d22211f15dc0d2df4be141954340b7da79d10df15dc03e2075e041954340ed7a0ed10df15dc0192ab5cd43954340779263a10cf15dc0846adecc43954340ac32f8a00cf15dc04c1762f5479543408856ddd90df15dc0e1d638f647954340bdf671d90df15dc05daa2dd049954340ab2688ba0ff15dc0f26904d1499543408073902111f15dc0f26904d149954340
  bbox:
  - -119.7666709
  - 39.1660729
  - -119.7663958
  - 39.1663152
publishable: false
footprint_problem: reassigned-named
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003440 — Carson City Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Carson City Post Office (former U.S. Post Office/Courthouse, 1888-91, M.E. Bell), 401 N Carson. NPS Text Section 7 + Photos viewed. 85x73 ft, 3.5 stories + basement, T-plan major axis E-W, faces W, granite ashlar foundation/water table, moulded red brick stretcher bond, belt courses/corbeling, yellow sandstone trim/lintels, entry behind four-bay arcade, ten granite steps spanning arcade, complex gabled+hipped sheet-metal roofs, conical roof clock tower.

## Match decision

REASSIGNED: top c18b50ee (5598 m2, 91x71 m merged complex) rejected; chosen 499dcce5 'Paul Laxalt State Building' (558 m2, 24x27 m) size-convergent with 85x73 ft nomination and at 401 N Carson. Score 18.2/dist 21.8 in tranche because NRHP point falls in merged polygon; name/address/dimension convergence governs. Flagged.
Anchor = footprint ring vertex-mean (-119.76651062222221, 39.16620797777777),
never the NRHP point [-119.76672263299997, 39.16650709800007]. Footprint 557.9 m2,
dist 21.8 m, score 18.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Paul Laxalt State Building'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Clock tower enlarged to 5.0 m square full-height NW tower with clock dials W/N, corbelled cornice, conical roof to 17.45 m + finial; four-bay W arcade (5 piers, arched bays, entablature) with 10 spanning granite steps; gabled W bar and hipped E stem as separate roof masses. Reassigned-named anchor unchanged/flagged.

Heights: eave 11.5 m, total 17.5 m. Eave 11.5 m 3.5 stories; clock tower conical total 17.5 m photo proportion; candidate Overture height 14.56 m between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 79003440 Carson City Post Office

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2.5/4/3 = 3.10
Verdict: HELD
Largest discrepancy: Clock tower is small conical cap vs prominent tower in photo, four-bay entry arcade/ten granite steps missing, complex gabled+hipped roof simplified.
footprintProblem: reassigned-named

## Assessment
3.5-story red-brick T block, sandstone trim, belt courses and reassigned 558 m2 named footprint size-convergent with 85x73 ft.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Enlarge clock tower, build W arcade + spanning steps, separate gable/hip roof masses, verify reassigned anchor.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Clock tower enlarged to 5.0 m square full-height NW tower with clock dials W/N, corbelled cornice, conical roof to 17.45 m + finial; four-bay W arcade (5 piers, arched bays, entablature) with 10 spanning granite steps; gabled W bar and hipped E stem as separate roof masses. Reassigned-named anchor unchanged/flagged.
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

Re-Judge scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Clock tower enlarged and four-bay W arcade with ten granite steps built, but tower/arcade are not legible in stage-5 render, complex gabled/hipped roof remains simplified and red brick reads tan; reassigned named footprint flagged.
footprintProblem: reassigned-named

Assessment: 3.5-story T block, sandstone trim/belt courses and 558 m2 named footprint size-convergent with 85x73 ft nomination.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
