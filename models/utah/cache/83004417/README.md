---
nrhp_ref: 83004417
name: Baker, Samuel, House
state: utah
county: cache
city: Mendon
address: 150 W. 200 North
gers_id: 9006e526-1ef1-4cf1-b073-dbcc7dd8f873
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.98035102
lat: 41.71296107
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004417
anchor:
  lon: -111.98035102
  lat: 41.71296107
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a62bd846bcfe5bc0d9ea724a40db4440f9e41714bcfe5bc02590b70144db44405d73a2b8befe5bc060a8685144db44408d2551d4befe5bc002ee1e4542db444027744d37bffe5bc02668dd5042db4440daa8f34dbffe5bc0387de2a540db4440a62bd846bcfe5bc0d9ea724a40db4440
  bbox:
  - -111.9804263
  - 41.7128995
  - -111.9802294
  - 41.7130224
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

# 83004417 — Baker, Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Early-1870s 1.5-story hall-and-parlor rubble stone house facing east, ashlar quoins, plain cornice/frieze, c.1880 stone T extension rear, 1890 frame kitchen NE corner, facade reoriented south with 2 gabled porches (east over original door, south over west wing), spindled ornament. Photo p.1 viewed (stone facade, central gabled porch).

## Match decision

Nearest 18.6 m, score 21.4 (<34), margin 12.4; 180 m2 fits house+T, assumptive nearest-convergence, identity_held.
Anchor = footprint ring vertex-mean (-111.98035102, 41.71296107),
never the NRHP point [-111.98056701199994, 41.71281786700007]. Footprint 180.1 m2,
dist 18.6 m, score 21.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.8 m. 1.5 stories scaled from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Both gabled porches (south reoriented + east original), T extension and NE frame kitchen separated/detailed, openings all elevations. Identity unproven from cache.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 83004417 Baker, Samuel, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Identity unproven (18.6 m, score 21.4); reoriented facade/second gabled porch and frame kitchen not resolved.
footprintProblem: unsure-match
Fix instructions: Prove identity; model both porches, T extension, NE frame kitchen.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (18.6 m, score 21.4); both gabled porches, T extension and NE frame kitchen now modelled but placement is inference.
footprintProblem: unsure-match
Regression check: No regression: regular openings all elevations, porch silhouettes added without irregular windows.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Form at bar but identity-held stays HELD, footprint <3.
