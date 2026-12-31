---
nrhp_ref: 82004114
name: Riggs, Zial, House
state: utah
county: cache
city: Wellsville
address: 94 S. 100 E St.
gers_id: fc538652-a2fb-4e23-954f-e68b5956ba80
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.93087005
lat: 41.63684133
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004114
anchor:
  lon: -111.93087005
  lat: 41.63684133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000015ebafb291fb5bc01b74f85a86d1444031fb86d393fb5bc0dfe57d7786d14440d2f24de493fb5bc040845db983d14440cca5a77e94fb5bc07b40eac083d144409000248994fb5bc0352493f881d14440afdd87cd91fb5bc035f680d481d1444015ebafb291fb5bc01b74f85a86d14440
  bbox:
  - -111.9309409
  - 41.6367746
  - -111.9307677
  - 41.6369161
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004114 — Riggs, Zial, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1868 native sandstone 1.5-story hall-and-parlor, 1-story rear lean-to, 3-bay symmetrical facade, gable-end chimneys, Greek Revival low pitch, plain entablature, cornice returns, upstairs windows half size, coursed ashlar raised joints, cream limestone quoins, east wall red brick, small hipped porches front+back added 1900s. Photo p.1 viewed (stone facade, hipped porch, 3 bays). Front taken west (inference).

## Match decision

Nearest 9.7 m, score 30.3 (<34), margin 9.1; 184 m2 fits house+lean-to, assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.93087005, 41.63684133),
never the NRHP point [-111.93102710699998, 41.63676128100008]. Footprint 183.8 m2,
dist 9.7 m, score 30.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.0 m. 1.5 stories, low Greek Revival pitch from photo; Overture height 5.65 m ML between eave/ridge.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Roof pitch lowered to Greek Revival, cornice returns + cream quoins, lean-to openings all sides, half-size upstairs windows side/rear rhythm. Red-brick east wall not separable in 4-material palette (noted); identity unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 82004114 Riggs, Zial, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held; stays HELD.

Final scores: 3/4/3/4/2 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Identity unproven (9.7 m, score 30.3); roof pitch too steep for low Greek Revival, rear lean-to blank.
footprintProblem: unsure-match
Fix instructions: Prove identity; lower pitch, cornice returns, cream quoins, red-brick east wall.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3/3.5/3/4/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven (9.7 m, score 30.3); roof still steeper/heavier than low Greek Revival photo and red-brick east wall not separable.
footprintProblem: unsure-match
Regression check: No window-rhythm regression; lean-to openings added regularly, small eave triangles are roof/painter artifacts checked at 225, not floating dormers.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held stays HELD, footprint <3; massing also below pass quality.
