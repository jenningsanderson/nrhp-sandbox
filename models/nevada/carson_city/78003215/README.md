---
nrhp_ref: 78003215
name: St. Peter's Episcopal Church
state: nevada
county: carson_city
city: Carson City
address: 312 N. Division St.
gers_id: 50dfb49a-20a2-445d-87d9-0df23806d8bb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7700187
lat: 39.1656782
eave_height_m: 6.0
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003215
anchor:
  lon: -119.7700187
  lat: 39.1656782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005ede776748f15dc037ca558737954340fdb561b94af15dc0f508da893795434027350fbb4af15dc06fdb526232954340f3b4577a48f15dc0455ca560329543402855ec7948f15dc06341069733954340dd25715644f15dc00f43ab933395434048669a5544f15dc061ab5f4436954340283ee36748f15dc049699148369543405ede776748f15dc037ca558737954340
  bbox:
  - -119.7701862
  - 39.1655999
  - -119.7697958
  - 39.1657574
publishable: false
footprint_problem: unsure-match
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

# 78003215 — St. Peter's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

St. Peter's Episcopal Church, 312 N Division (1867-68, enlarged 1873-74). NPS Text Section 7 + Photos viewed. Original 46x27 ft with tower/steeple topped by cross; enlarged 24 ft (auditory 70 ft), two wings same height as main (lecture/Sunday-school 58x21 ft together), gallery E end entered from tower vestibule, overall about 25x81 ft 3x6 bays (HABS), medieval/classical origins, coloured leaded glass intersecting-tracery windows, arcaded chancel screen inside.

## Match decision

Top score 39.6 (>=34), dist 0.4 m, margin 13.1. Duplicate flag: same GERS was top candidate for Curry House 87000501 - resolved, church keeps 50dfb49a, Curry reassigned to named d9750916.
Anchor = footprint ring vertex-mean (-119.7700187, 39.1656782),
never the NRHP point [-119.77004384199995, 39.16561730500007]. Footprint 408.3 m2,
dist 0.4 m, score 39.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 19.0 m. Nave eave 6.0 m / ridge 10 m; tower+spire+cross total 19 m photo proportion; Overture 5.81 m ML ~ eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Tower slimmed, belfry stage with Gothic openings + cornice, slender steep steeple + cross (total 19.2 m); E wings split with separate roofs, nave roof stops at wings; disc tracery lights over nave/wing arches.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003215 St. Peter's Episcopal Church

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Tower spire is squat pyramid vs slender steeple in photo, and enlarged nave/wings (58x21 ft) merge into one long roof; tracery windows simplified.
footprintProblem: assumptive

## Assessment
Nave+tower+cross, wings and arched windows present; duplicate-GERS resolved in church's favour, 408 m2.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Slim/steepen steeple with belfry stages, separate wing roofs, add intersecting-tracery window pattern.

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
Largest discrepancy: Tower slimmed with belfry/cornice and wings split, but steeple still reads squat pyramid vs slender spire in photo and tracery windows remain simplified.
footprintProblem: assumptive

Assessment: Nave, tower with cross, separate E wing roofs, disc tracery lights and arched windows present; duplicate-GERS resolved in church's favour, 408 m2.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
