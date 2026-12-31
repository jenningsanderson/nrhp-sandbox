---
nrhp_ref: 96000589
name: Richmond Relief Society Hall
state: utah
county: cache
city: Richmond
address: 15 E. Main St.
gers_id: 906a07dc-afc4-40ce-8c1a-6fdb07671dd2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.80820879
lat: 41.92535756
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000589
anchor:
  lon: -111.80820879
  lat: 41.92535756
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d171daf8b8f35bc0065b368474f64440dcffb6ddbaf35bc07dd34f9374f644400c9b5ce7baf35bc0de712fd571f6444053927538baf35bc061f426d071f644409b6fe93dbaf35bc08b790c4570f64440b3b7efacb8f35bc067ff4d3970f644406cda7ba7b8f35bc031708ad871f6444036ad1402b9f35bc0efae0edb71f64440d171daf8b8f35bc0065b368474f64440
  bbox:
  - -111.8082827
  - 41.9252998
  - -111.8081454
  - 41.9254326
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000589 — Richmond Relief Society Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1880-82 Richmond Relief Society Hall: 1.5-story wood frame 21x41 ft, novelty siding, cornerboards, stone foundation, front porch (early addition) facing north, 6-over-6 sash, 2 upstairs windows above porch, 3 evenly spaced windows each side, paneled doors with transoms, 5.5 ft rear extension with diamond window east, simple wood-shingle gable roof, brick chimney east side. Photo p.1 viewed (gable side, porch hood).

## Match decision

Nearest 307 m2 at 11.2 m rejected: size contradicts documented 21x41 ft (80 m2) hall, merged/wrong building; reassigned to 130 m2 footprint 12.8 m (11.4x14.7 m) by size convergence. NRHP point latitude also inconsistent with Main St addresses nearby, identity_held.
Anchor = footprint ring vertex-mean (-111.80820879, 41.92535756),
never the NRHP point [-111.808272967, 41.925189526000054]. Footprint 130.3 m2,
dist 12.8 m, score 27.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.4 m. 1.5 stories from text/photo; footprint larger than 21x41 ft, hall centred in trace.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Shrunk to documented 21x41 ft, rear extension with diamond (disc) window east, 3 side windows each side, upstairs pair, cornerboards.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 96000589 Richmond Relief Society Hall (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held size-convergence reassignment; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Footprint 130.3 m2 vs documented 21x41 ft (~80 m2); hall centred in trace, diamond-window rear extension weak.
footprintProblem: too-big
Fix instructions: Rematch/shrink to documented plan; 6-over-6 sash, upstairs pair, diamond window, east chimney.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/4/3.5/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Size-convergence reassignment identity unproven; model shrunk to documented 21x41 ft with diamond-disc rear extension, 3 side windows, upstairs pair and chimney, but placement in 130 m2 trace inferred.
footprintProblem: unsure-match
Regression check: No regression: regular 6-over-6 rhythm, porch/gable silhouette matches photo.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held stays HELD, footprint <3 despite form above bar.
