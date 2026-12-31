---
nrhp_ref: 82004108
name: Lee, John E., House
state: utah
county: cache
city: Hyde Park
address: 123 W. Center St.
gers_id: 3d9f604f-92d7-4cd2-851b-3f2d255f9eb4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.82224077
lat: 41.79941017
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004108
anchor:
  lon: -111.82224077
  lat: 41.79941017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c8ce3769ef45bc0c86361e355e64440cc63cdc8a0f45bc0e6aa1ed555e64440f5cb71b8a0f45bc060f3604150e644402054f3669ef45bc0d76b7a5050e644402c8ce3769ef45bc0c86361e355e64440
  bbox:
  - -111.8223135
  - 41.7993242
  - -111.8221681
  - 41.7994961
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004108 — Lee, John E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

2-story brick modified-L house, stone foundation, hipped central mass, gabled bays south+east, front gable wood-shingled with half-round window, 3 sash windows behind 4 cast-iron Corinthian columns with flat entablature/balcony, three-sided bay with balcony above, wrap porch on 4 Doric columns, double front door, yellow-brick/stone lintels. Photo p.1 viewed (front gable, bay, porch right). Front taken south (inference).

## Match decision

Nearest 9.6 m, score 30.4 (<34), margin 2.9 over 12.5 m candidate; size 221 m2 fits large 2-story house, assumptive nearest-convergence, identity_held.
Anchor = footprint ring vertex-mean (-111.82224077, 41.79941017),
never the NRHP point [-111.82239731699997, 41.79935471500005]. Footprint 221.0 m2,
dist 9.6 m, score 30.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.2 m. 2 stories + front gable scaled from photo; Overture height 5.07 m ML below eave.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Three-sided bay prism with windows+balcony rail, 4 columns+entablature before 3 upper sash, half-round gable window enlarged, wrap porch, side/rear rhythm both floors. Identity still unproven (could-not-fix from cache).

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 82004108 Lee, John E., House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held: no exact-name/coordinate proof; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Identity unproven (nearest 9.6 m, score 30.4, margin 2.9); three-sided bay/balcony and wrap porch muddled, front gable balcony missing.
footprintProblem: unsure-match
Fix instructions: Prove identity first; then rebuild bay+balcony, Corinthian/Doric porches, half-round gable window.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Identity still unproven (9.6 m, score 30.4, margin 2.9); bay/balcony/porch now read but front orientation remains inference.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: regular sash rhythm both floors, half-round gable window enlarged without irregular openings, no floating features beyond painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Quality now at bar on form, but identity-held stays HELD and footprint <3.
