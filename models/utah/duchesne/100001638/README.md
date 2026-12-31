---
nrhp_ref: '100001638'
name: Myton Presbyterian Church
state: utah
county: duchesne
city: Myton
address: 225 E 100 S
gers_id: 59720df5-040b-4319-8969-bae0ca4d6859
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.05953844999999
lat: 40.193690333333336
eave_height_m: 4.5
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001638
anchor:
  lon: -110.05953844999999
  lat: 40.193690333333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097e1e423ce835bc061e28fa2ce184440309a3a34d1835bc05baf8e88ce184440244b4112d1835bc0478bd8ccc6184440e921bf23cf835bc04dbed9e6c6184440f570b845cf835bc06869b812cb1844405b0e4f0ace835bc0b6622420cb18444097e1e423ce835bc061e28fa2ce184440
  bbox:
  - -110.0596438
  - 40.1935669
  - -110.0594507
  - 40.193806
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001638 — Myton Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Myton Presbyterian Church (1914), Carpenter Gothic frame, front-gabled rectangular chapel 55x30 ft with 12x12 ft square tower at SW corner (entrance, double door + transom), large leaded Gothic window, 1/1 double-hung windows, white weatherboard, concrete foundation; 1967 moved cottage manse + hyphen and c.1990 rear shed addition modelled as lower north/east volumes. Photos in Text PDF viewed (Photos PDF not digitized). Contributing outhouse not modelled.

## Match decision

Nearest candidate 59720df5 dist 8.4 m, score 31.6, 330 m2 L-plan: south leg is chapel+tower, north/east leg the manse/hyphen/rear addition complex - size/orientation convergent, no rival within 39 m. Accepted as merged complex footprint, identity held for the merged trace.
Anchor = footprint ring vertex-mean (-110.05953844999999, 40.193690333333336),
never the NRHP point [-110.05957999999998, 40.19349200000005]. Footprint 329.8 m2,
dist 8.4 m, score 31.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.5 m, total 10.6 m. Eave 4.5 m / total 10.6 m from nomination description + photo proportion; Overture height 4.271609306335449 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

12x12 ft SW tower raised/sharpened (walls 9.3 m, steep cap 12.4 m) with louvered vents and Gothic belfry openings on all four tower walls, double door + transom; large diamond-pattern Gothic window centred in the south gable; west bank of five 1/1 windows + shorter + pair as regular rectangles, mirrored on the east; white weatherboard/grey trim; hyphen/manse/rear shed subordinated (rear addition now shed-roofed, lower). Merged L footprint still flagged.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Myton Presbyterian Church (100001638)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: White Carpenter Gothic chapel reads beige and squat: tower/belfry is too short with no louvered vents or open belfry, the large diamond Gothic south window and west bank of five 1/1 windows are missing/sparse, and manse/hyphen masses compete with the 55x30 ft chapel.
footprintProblem: merged

## Fix instructions

Raise and sharpen the 12x12 ft SW tower with louvered vents, belfry openings and steep cap; add the large diamond-pattern Gothic window centred in the south gable, tower double door+transom, and the west bank of five plus shorter/paired 1/1 windows as regular rectangles; recolour white weatherboard with grey trim; subordinate hyphen/manse/rear shed volumes and flag the merged L footprint.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: White chapel and raised SW tower now read, but manse/hyphen/rear volumes still compete in one merged L mass, the large Gothic south window renders as shards, and belfry openings are not clearly louvered.
footprintProblem: merged
Regression check: Improved vs stage-3 (white weatherboard, taller tower, window bank); no silhouette regression, shard artefacts in Gothic/window openings remain.
