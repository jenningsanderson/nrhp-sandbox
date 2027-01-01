---
nrhp_ref: 82004113
name: Douglas General Mercantile
state: utah
county: cache
city: Smithfield
address: 100 Main St.
gers_id: aae001ca-d8cf-40f1-a413-4b0a314661be
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.83239893
lat: 41.8342467
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004113
anchor:
  lon: -111.83239893
  lat: 41.8342467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d65f21744f55bc06308a5d4caea444088bce5ea47f55bc098bf42e6caea4440b7578bf447f55bc05f43705cc6ea444072a02c2144f55bc0298cd24ac6ea44400d65f21744f55bc06308a5d4caea4440
  bbox:
  - -111.8325168
  - 41.8341764
  - -111.8322811
  - 41.834317
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004113 — Douglas General Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Two-story rectangular mercantile 35x65 ft, 27 ft high; stone rear/side walls 3 ft thick, brick upper facade, coursed sandstone lower facade, sandstone quoins, false-front gable projection hinting gable roof (metal-covered), symmetrical facade: recessed central door between 2 windows, 3 windows above, segmental brick arches with keystones, stone lugsills. Photo p.1 viewed (false front, 3+3 openings). Facade taken west to Main St (inference).

## Match decision

Point-in-footprint, score 90.0, margin 58.6; accepted. Footprint 19.5x15.5 m vs documented 10.7x19.8 m: trace rotated/merged slightly, massing kept inside trace (inference).
Anchor = footprint ring vertex-mean (-111.83239893, 41.8342467),
never the NRHP point [-111.83235808799998, 41.83422944500006]. Footprint 296.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.2 m. 27 ft = 8.2 m total per nomination.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Shrunk to documented 35x65 ft plan, false-front gable projection only (full gable removed, lower metal gable behind), stone lower/brick upper split, quoins, arched side/rear bays both floors.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 82004113 Douglas General Mercantile (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint but size contradicts nomination; footprint fit fails.

Final scores: 3/4/3/3/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Footprint 296.5 m2 vs documented 35x65 ft (~211 m2); false-front gable projection replaced by full gable roof over whole block.
footprintProblem: too-big
Fix instructions: Rematch/shrink to documented plan; false front only, metal gable behind, stone lower/brick upper split.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/4/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Stone-lower/brick-upper split still weak in single tan wall texture (mean 161,126,98) and side arched bays are partly invented; false-front-only + lower metal gable and documented 35x65 ft plan now correct.
footprintProblem: none
Regression check: No regression vs stage-3: facade 3-over-3 rhythm regular, full-gable error removed, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Footprint now fits documented plan (point-in trace), but mean below 3.5 on materials, so HELD on quality.
