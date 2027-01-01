---
nrhp_ref: 86000731
name: Richmond Community Building
state: utah
county: cache
city: Richmond
address: 6 W. Main
gers_id: 8dfd7c6d-3325-49ca-bc27-6e5b83a02672
overture_version: 2
status: finished
held_reason: null
lon: -111.80917585
lat: 41.92293145
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000731
anchor:
  lon: -111.80917585
  lat: 41.92293145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000082583673c8f35bc08dbd721827f644408b3963f3ccf35bc03ff2182f27f6444002b27c02cdf35bc0250bf37920f64440c10aa650ccf35bc0d20c987620f64440df686c54ccf35bc0c7dadfd91ef644408832af7ec7f35bc0ea268cc11ef64440e135f977c7f35bc0cb773aa121f6444006572f75c6f35bc04efa319c21f64440003b376dc6f35bc0db04ce0825f644403476d377c8f35bc06abfb51325f6444082583673c8f35bc08dbd721827f64440
  bbox:
  - -111.8093878
  - 41.9228136
  - -111.808986
  - 41.9230708
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 86000731 — Richmond Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1936-37 Richmond Community Building, PWA Moderne/Colonial Revival red brick: front section one story, 2 identical projecting wings connected by narrow hyphen, flat roof, grey concrete coping, rounded moderne corners, 3 brick belt courses below eaves, cast-concrete architrave entrances in each wing, hyphen entrance porch with stylized classical doorway/transom/sidelights; rear west gymnasium parapeted gable roof with concrete-capped piers + stylized finial, east rear lower section. Photo p.1 viewed (wings+hyphen front). Front taken south to Main St (inference).

## Match decision

Point-in-footprint, score 90.0, margin 74.4; accepted. Distant 'Richmond City Library' candidate belongs to 84000147, rejected here.
Anchor = footprint ring vertex-mean (-111.80917585, 41.92293145),
never the NRHP point [-111.80914896999997, 41.92293168400005]. Footprint 789.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.6 m. Front wings 1 story, rear gym taller, from photo/text.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Rounded Moderne corners, 3 belt courses, architrave entrances, gym piers/finial/openings all sides, rear rhythm.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 86000731 Richmond Community Building (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint score 90; identity accepted, quality below bar.

Final scores: 3/3/3/4/4 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Rear gymnasium is tall blank block; rounded Moderne corners, 3 belt courses, architrave entrances/finial missing.
footprintProblem: none
Fix instructions: Round corners, belt courses, wing entrances, gym piers/finial and openings.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: Rounded Moderne corners/belt courses/architraves still simplified and gym finial tiny, but wings/hyphen, entrances and gym piers/openings now read.
footprintProblem: none
Regression check: No regression: regular openings front/rear, flat front roofs flat, parapeted gym gable silhouette retained.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; point-in footprint identity accepted.
