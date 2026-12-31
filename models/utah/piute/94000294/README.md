---
nrhp_ref: '94000294'
name: Morrill, John and Ella, House
state: utah
county: piute
city: Junction
address: 95 N. Main St.
gers_id: d104b78e-ab6c-4a91-bd4f-405a3000f27f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.22037055
lat: 38.23814721666667
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000294
anchor:
  lon: -112.22037055
  lat: 38.23814721666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cf92b6a71a0e5cc0c758b78b7a1e4340a51309a61a0e5cc0860d05227a1e4340a0fd4811190e5cc03f479a2e7a1e4340edf6b41e190e5cc0b4c7b02f7e1e4340c20f73ee1b0e5cc06cd333187e1e4340d43549e21b0e5cc0cd5da6817a1e4340cf92b6a71a0e5cc0c758b78b7a1e4340
  bbox:
  - -112.2204548
  - 38.2381022
  - -112.22028
  - 38.2382259
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000294 — Morrill, John and Ella, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

John and Ella Morrill House (1895), 1.5-story Victorian Gothic cross-wing brick house on native stone foundation, full-height rear extension, main east entry adjacent to projecting octagonal bay opening onto substantial porch with balcony above, scroll-cut bargeboards on roof/dormer eaves, original 2/2 double-hung windows, NE porch, dormers on east roof. Photo 1 viewed. Non-contributing garage SW not modelled.

## Match decision

Nearest candidate d104b78e dist 9.5 m, score 30.5, 194 m2, convergent with substantial cross-wing house at NE corner of block facing Main St; 87 m2 candidate 15.5 m away rejected as garage/outbuilding scale. Accepted under nearest<=25 m convergence.
Anchor = footprint ring vertex-mean (-112.22037055, 38.23814721666667),
never the NRHP point [-112.22052894599994, 38.23807554800004]. Footprint 193.5 m2,
dist 9.5 m, score 30.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.4 m. Eave 4.8 m / total 8.4 m from nomination description + photo proportion; Overture height 3.3818798065185547 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Re-massed as intersecting cross gables (steep east front gable south, east-slope gable north, rear gable lowered so walls read); dormers moved onto the east roof slope; octagonal bay moved to the east entry/porch junction; NE porch + upper balcony retained with posts/railings; regular 2/2 double-hung windows, attic Gothic light in front gable; brick on native-stone plinth, chimneys seated on lowered roofs.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — John and Ella Morrill House (94000294)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 2/2/2/2/3 = 2.20
Verdict: HELD
Largest discrepancy: The cross-wing Victorian Gothic identity — steep intersecting gables, dormers with scroll bargeboards, octagonal bay and full porch with balcony — is buried under one oversized dark roof; openings are sparse X-marked rectangles.
footprintProblem: none

## Fix instructions

Re-mass as intersecting cross gables at 1.5 stories with the projecting octagonal bay, dormers on the east roof and scroll-cut bargeboards; make the NE porch and upper balcony a legible full feature with posts/railing; use regular 2/2 double-hung windows in documented bays; recolour to brick on a native-stone foundation (not pale tan) and shrink roof planes so walls read.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Oversized dark cross-gable roof mass still buries the 1.5-story walls; octagonal bay and scroll bargeboards are not legible and windows render as irregular white-sharded shapes despite porch/balcony and dormers now reading.
footprintProblem: none
Regression check: Improved vs stage-3 (brick, dormers on slope, porch/balcony); no new massing regression, opening regularity regressed/unchanged via shard artefacts.
