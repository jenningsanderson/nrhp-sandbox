---
nrhp_ref: 85000250
name: Clarkston Tithing Granary
state: utah
county: cache
city: Clarkston
address: 80 West Center St.
gers_id: e4ddaf14-490e-4d0b-9ab1-dc4ef9d7d60f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05305395
lat: 41.91991403
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000250
  secondary: https://en.wikipedia.org/wiki/Clarkston_Tithing_Granary
anchor:
  lon: -112.05305395
  lat: 41.91991403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007847212466035cc08db2237abef54440d927806264035cc004fd2a65bef54440c1cea85464035cc0f72e9402c1f5444061ee491666035cc0eb24b616c1f544407847212466035cc08db2237abef54440
  bbox:
  - -112.0531092
  - 41.9198729
  - -112.0529987
  - 41.9199551
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000250 — Clarkston Tithing Granary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF is a 1,924-byte placeholder (undigitized); form taken from MPS text + secondary sources, labelled inference.

## Evidence

c.1905 one-story frame tithing granary, gable roof, shed-roof porch (secondary: Wikipedia/HMDB marker; MPS nomination text in cache, Photos PDF undigitized placeholder). Moved 2018 from E 100 S to 88/80 W Center St, restored as DUP museum. Inference: plain board walls, few small openings, loading door under porch.

## Match decision

Candidates near NRHP point rejected: point is displaced from both original and 2018 sites, nearest 291 m2 buildings contradict small frame granary. Reassigned to Overture footprint at documented 2018 site coords 41.91993,-112.05306 (centroid within ~2 m, 11.4x9.3 m) from overture-utah-buildings.json (Overture 2026-12-16.0).
Anchor = footprint ring vertex-mean (-112.05305395, 41.91991403),
never the NRHP point [-112.05244319299999, 41.91816662200006]. Footprint 106.0 m2,
dist 0.0 m, score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.8 m. One-story granary scaled from secondary description vs 11.4x9.3 m footprint (inference).
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Filled trace, board battens, wide loading door under full porch, side/rear openings. No nomination photo in cache (placeholder) - openings remain labelled inference; could-not-fix photo.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000250 Clarkston Tithing Granary (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Moved-granary reassignment PROVEN: 2018 move to 88/80 W Center, published coords 41.9199306,-112.05306 match footprint centroid ~2 m; NPS additional documentation 80 West Center St. Identity accepted, quality held.

Final scores: 3/2/3/3/3 = 2.80
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: No nomination photo (1,924-byte placeholder); openings/board walls are inference and model 8.7 m wide underfills 11.4x9.3 m trace.
footprintProblem: too-small
Fix instructions: Get current photo of moved granary; verify porch/loading door/openings and fill trace.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: No nomination photo (1,924-byte placeholder confirmed in cache); porch/loading-door/board openings remain labelled inference despite filling trace. Identity PROVEN explicitly: cache Text records move to 90 W. Center St (README 88/80 W Center variant) and README published coords 41.9199306,-112.05306 match footprint anchor -112.05305395,41.91991403 within ~2 m.
footprintProblem: none
Regression check: No regression: regular small openings, full porch/loading door added, gable silhouette plain as documented.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity proven, footprint now fits, but mean below 3.5 and no category evidence for openings/materials above 3, so HELD on quality/evidence, not identity.
