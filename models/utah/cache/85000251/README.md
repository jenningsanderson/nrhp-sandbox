---
nrhp_ref: 85000251
name: Hyrum Stake Tithing Office
state: utah
county: cache
city: Hyrum
address: 26 W. Main St.
gers_id: c38c7e53-7891-458d-85ed-ef1fdaff5b6d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.8559899
lat: 41.63426523
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000251
  secondary: https://jacobbarlow.com/tag/tithing-offices/
anchor:
  lon: -111.8559899
  lat: 41.63426523
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005f5d15a8c5f65bc0e3d6ee682dd14440a70c7789c5f65bc08645fb0e34d144407a02bc60cbf65bc06227614b34d1444033535a7fcbf65bc054782ba62dd14440fe00b562c9f65bc036035c902dd14440c344285bc9f65bc012b177352fd14440f9d3ebbbc7f65bc071b9b0242fd14440359078c3c7f65bc0014cbe7e2dd144405f5d15a8c5f65bc0e3d6ee682dd14440
  bbox:
  - -111.8561705
  - 41.6341983
  - -111.8558067
  - 41.6344084
publishable: false
footprint_problem: merged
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

# 85000251 — Hyrum Stake Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF is a 1,924-byte placeholder (undigitized); form from MPS text + removal documentation, labelled inference.

## Evidence

1910 Hyrum Stake tithing office, tithing-office type No.3 family (like Richmond 85000256: one-story brick, pyramid roof, gabled entrance pavilion, domed cupola) per MPS/secondary; removed from NR 2018 for loss of integrity after 2006-07 multi-wing addition almost surrounds it, obscuring all but part of primary facade. Historic core modelled, additions not filled.

## Match decision

Point-in-footprint 620 m2 score 90 but trace is core+additions merged; core modelled in south portion facing Main St (inference), identity_held.
Anchor = footprint ring vertex-mean (-111.8559899, 41.63426523),
never the NRHP point [-111.85583350499996, 41.634283451000044]. Footprint 619.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.2 m. Type-No.3 proportions from Richmond analogue (inference).
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Core shrunk inside merged trace, domed cupola enlarged (r1.15, finial), pavilion enlarged, arched bays all elevations. No photo/core proof in cache; type-No.3 analogue inference labelled.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000251 Hyrum Stake Tithing Office (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held merged + removed-from-NR additions; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: No photo (placeholder); form is Richmond type-No.3 analogue inference inside 619.8 m2 core+additions merged trace, cupola undersized.
footprintProblem: merged
Fix instructions: Prove historic core extent/facade from current imagery; enlarge cupola/pavilion.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: No photo (placeholder) and historic core extent inside 620 m2 core+additions merged trace unproven; type-No.3 analogue form, enlarged domed cupola/pavilion are inference.
footprintProblem: merged
Regression check: No regression: arched bays regular all elevations, cupola silhouette enlarged, pyramid roof intact.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Merged/identity-held stays HELD, footprint <3.
