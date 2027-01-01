---
nrhp_ref: 85000799
name: Lewiston Community Building
state: utah
county: cache
city: Lewiston
address: 29 S. Main St.
gers_id: 5195fc9f-73bd-4b8d-bc2f-51b0f9c79a52
overture_version: 2
status: finished
held_reason: null
lon: -111.85623458
lat: 41.97538104
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000799.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000799.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000799
anchor:
  lon: -111.85623458
  lat: 41.97538104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c166ca98ccf65bc01ccaf55be0fc4440ad5ffaa8d0f65bc01092054ce0fc44409b0b1291d0f65bc0942b6112d3fc4440ab477595c9f65bc0c4dd0f2ed3fc4440f224e99ac9f65bc02d12c946d6fc4440a4816962cbf65bc0f2553c3fd6fc44403f5d386bcbf65bc0ddbefd6fdbfc4440268bfb8fccf65bc06041f56adbfc4440c166ca98ccf65bc01ccaf55be0fc4440
  bbox:
  - -111.8564856
  - 41.9751914
  - -111.8560537
  - 41.9755969
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000799 — Lewiston Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Lewiston Community Building: nomination Text PDF in NPS host is a wrong-document scan (Los Ojos Hatchery, NM) — labelled; form from Photos p.1 viewed: large 2-story dark brick flat-roofed community block, regular rectangular window bays both floors, central entrance with canopy/sign band, slightly projecting corner/end bays, long side elevation with tall narrow windows. Inference: PWA-era brick detailing, parapet coping.

## Match decision

Score 39.5, 0.5 m, margin 11.4; accepted. 1171 m2 large block fits photo.
Anchor = footprint ring vertex-mean (-111.85623458, 41.97538104),
never the NRHP point [-111.85627979299994, 41.97518837800004]. Footprint 1170.7 m2,
dist 0.5 m, score 39.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.3 m. 2 stories from photo; flat roof kept flat. Text PDF wrong-document, heights inference.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Projecting corner/end bays, pier-divided enlarged window bays all elevations, entrance canopy/sign band. Correct Section 7 could-not-fix (wrong-document PDF in cache, no NPS fetch).

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000799 Lewiston Community Building (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 39.5 at 0.5 m, 1170.7 m2; identity accepted, evidence/quality held.

Final scores: 4/3/2/4/4 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Nomination Text PDF is wrong document (Los Ojos Hatchery, NM); model is generic brick block, windows tiny, corner/end bays and entrance canopy weak.
footprintProblem: none
Fix instructions: Obtain correct Section 7; enlarge window bays, projecting bays, sign/canopy band.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Correct Section 7 still missing (cache Text is wrong-document Los Ojos Hatchery); window bays still small/narrow and canopy/sign band simplified vs photo.
footprintProblem: none
Regression check: No regression: pier-divided regular bays, projecting corner/end bays, flat roof remains flat.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar on photo evidence; identity accepted score 39.5/0.5 m, footprint fits.
