---
nrhp_ref: 94000553
name: Dat So La Lee House
state: nevada
county: carson_city
city: Carson City
address: 331 W. Proctor St.
gers_id: f270ea27-05a7-4771-8618-ea8cecedc5c0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7684874125
lat: 39.16545435
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000553
anchor:
  lon: -119.7684874125
  lat: 39.16545435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a16efb792ef15dc02286c20c3295434052e2845330f15dc03ac8900832954340eda64a4a30f15dc05085e40929954340417dcb9c2ef15dc03843160e2995434000bc4f9f2ef15dc0377f5d972b954340e2d3522f2ef15dc0cc3e34982b954340cb9184332ef15dc094ebb7c02f954340ad8fe2772ef15dc0ff2be1bf2f954340a16efb792ef15dc02286c20c32954340
  bbox:
  - -119.7685746
  - 39.1653149
  - -119.7684439
  - 39.1655899
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000553 — Dat So La Lee House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Dat So La Lee House, 331 W Proctor (c.1914, Abram Conn for Louisa Keyser). NPS Text Section 7 + Photos viewed. One-story gable-roof vernacular board-and-batten cottage, fronts N on W Proctor set back ~40 ft, smaller scale than neighbours, rectangular footprint shed-roof additions all sides except E, concrete-block foundation, plain vertical boards/battens, asphalt shingle gable+shed roofs, rear porch enclosed, original double-hung replaced aluminium sliders, front/rear doors original.

## Match decision

Assumptive flagged: top score 17.1, dist 22.9 m (<=25 m), margin only 1.0 over 9ebcf4f5 S; chosen f270ea27 (310 m2, 11x30 m) is oversize/long - includes additions, model is cottage + sheds in N portion, placement provisional. Anchor unverified.
Anchor = footprint ring vertex-mean (-119.7684874125, 39.16545435),
never the NRHP point [-119.76840397899997, 39.16511575100003]. Footprint 309.5 m2,
dist 22.9 m, score 17.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Shrunk to cottage+sheds in N portion of oversize 11x30 m footprint (S part empty, flag kept); vertical board-and-batten strips all walls, shed additions N/W/S, small scale.

Heights: eave 3.2 m, total 5.2 m. Eave 3.2 m / ridge 5.2 m one-story cottage photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 94000553 Dat So La Lee House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Cottage + shed additions are stretched in oversize 310 m2 11x30 m footprint; board-and-batten and small scale vs neighbours weak.
footprintProblem: too-big

## Assessment
One-story gable cottage, shed roofs and plain palette present; margin only 1.0, placement provisional.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Shrink to cottage+sheds in N portion, add vertical batten texture, verify footprint against S neighbour.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Shrunk to cottage+sheds in N portion of oversize 11x30 m footprint (S part empty, flag kept); vertical board-and-batten strips all walls, shed additions N/W/S, small scale.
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

Re-Judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Shrunk to cottage plus sheds in N portion with board-and-batten strips, but gable roof remains oversized/steep, battens read as posts, shed additions merge, and oversize 310 m2 11x30 m footprint (margin 1.0) leaves placement provisional.
footprintProblem: too-big

Assessment: One-story board-and-batten cottage, shed roofs and plain palette present.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
