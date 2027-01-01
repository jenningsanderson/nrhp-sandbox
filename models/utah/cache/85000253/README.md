---
nrhp_ref: 85000253
name: Paradise Tithing Office
state: utah
county: cache
city: Paradise
address: 8970 S. 200 West
gers_id: 6be3b89b-d1db-4e4a-959d-b4bee0b70c75
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.83804285
lat: 41.5692936
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000253
anchor:
  lon: -111.83804285
  lat: 41.5692936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008455ab65a1f55bc0dbc6fa61dfc84440415d4997a3f55bc0dbc6fa61dfc84440415d4997a3f55bc09a0bb7d7ddc844408455ab65a1f55bc09a0bb7d7ddc844408455ab65a1f55bc0dbc6fa61dfc84440
  bbox:
  - -111.8381098
  - 41.5692701
  - -111.8379759
  - 41.5693171
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 2.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000253 — Paradise Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1876 one-story brick Greek Revival temple-form tithing office, stone foundation, gable roof, boxed cornice returns, gable end to street, door to one side flanked by windows, large semicircular decorative arch in gable (name/date panel, lettering not modelled), long 2-over-2 sash, sandstone sills, oval-transom paneled doors, yellow-brick relieving arches/foundation line/arch outline, chimney slightly off-center on ridge. Photo p.1 viewed (gable facade, D.U.P. arch, 2 windows + door). Front taken west (inference).

## Match decision

Nearest 8.2 m, score 31.8 (<34), margin 7.0; 58 m2 small temple-form fits, assumptive, identity_held. Footprint 11.2x5.2 m elongated vs photo proportions, massing kept inside trace.
Anchor = footprint ring vertex-mean (-111.83804285, 41.5692936),
never the NRHP point [-111.83794259799998, 41.56920389600003]. Footprint 57.9 m2,
dist 8.2 m, score 31.8, sources ['Esri Community Maps'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.6 m. One story + steep gable from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Semicircular panel shrunk to gable disc (lettering not modelled), door separated from 2 sash, pitch lowered, cornice returns, foundation/arch trim bands thin, side/rear rhythm. Narrow trace retained (no wider footprint in cache; rematch could-not-fix).

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000253 Paradise Tithing Office (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held (8.2 m, score 31.8); stays HELD.

Final scores: 2/3/2/4/2 = 2.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: 11.2x5.2 m trace forces narrow steep gable; semicircular name/date arch rendered as huge round window, door/window merged.
footprintProblem: too-small
Fix instructions: Rematch wider footprint; semicircular panel (no lettering), separate door + 2 sash, yellow-brick arch outline.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 2.5/3.5/2.5/4/2 = 2.90
Verdict: HELD
Largest discrepancy: Narrow 11.2x5.2 m trace still forces steep narrow temple form vs photo proportions; semicircular name/date panel shrunk to small disc instead of large gable arch.
footprintProblem: too-small
Regression check: No window regression: door separated from 2 sash, regular side rhythm; pitch lowered but silhouette still too steep.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held and too-small trace, footprint <3, massing/features <3.
