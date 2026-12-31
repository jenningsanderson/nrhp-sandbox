---
nrhp_ref: 82004112
name: Providence LDS Chapel and Meetinghouse
state: utah
county: cache
city: Providence
address: 20 S. Main St.
gers_id: fe1ac5a4-851d-45c7-9dce-d03787e77449
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.81721892
lat: 41.70765647
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004112
anchor:
  lon: -111.81721892
  lat: 41.70765647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000eac836154ef45bc0c4a8b57a98da4440a13b777151f45bc023b1ee6998da444030df556a51f45bc031992a1895da44409c0eaeca4ff45bc06c55b71f95da44404e1542bd4ff45bc0f2ef8ee78eda44406ddb9cef4cf45bc0d5a8d1f58eda44401add41ec4cf45bc0d5ae09698dda444033535a7f4bf45bc07cabbf6f8dda444056cd188b4bf45bc0af64220093da44405110e1044bf45bc06da3a60293da444039ce12094bf45bc0ef7b8ad294da4440b6d5517a4bf45bc0313d06d094da4440aab46a7c4bf45bc05afe32ce95da4440095ee3e94bf45bc0307f85cc95da44401b9bc2ef4bf45bc088484dbb98da444037386cb64df45bc04d8cc0b398da4440d8182ab54df45bc0b814a12298da4440c03280014ef45bc08e95f32098da4440eac836154ef45bc0c4a8b57a98da4440
  bbox:
  - -111.8174709
  - 41.7074405
  - -111.8170788
  - 41.707786
publishable: false
footprint_problem: merged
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

# 82004112 — Providence LDS Chapel and Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

One-story stone Greek Revival temple-form meeting hall, gable roof, 4 bays long, entrance on gable end (west) centered between 2 windows, 4 evenly spaced round-arched multi-pane windows north wall, 22-in rubble walls, rusticated quoins, boxed cornice with returns, semicircular pediment motif, ram's-head arch over entrance; later additions removed 2 south windows. Photo p.1 viewed (hall + large later additions).

## Match decision

Point-in-footprint 827 m2 score 90 but trace merges hall with later meetinghouse additions (photo); original hall modelled in west portion only, do not fill merged trace, identity_held.
Anchor = footprint ring vertex-mean (-111.81721892, 41.70765647),
never the NRHP point [-111.81738166799994, 41.70770021800007]. Footprint 826.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.8 m. Tall one-story hall scaled from photo; Overture height 5.24 m ML near eave.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Hall shrunk to 4-bay temple form (~15.7x10.3 m) inside merged trace, quoins, cornice returns, ram's-head arch surround + semicircular pediment disc, arched bays all elevations. Hall extent within trace inferred; identity held.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 82004112 Providence LDS Chapel and Meetinghouse (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held merged trace; stays HELD.

Final scores: 3/4/3/4/2 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: 827 m2 trace merges hall with later additions; model bbox 21.0x16.7 m still reads as merged complex, not 4-bay hall alone.
footprintProblem: merged
Fix instructions: Prove hall extent within merged trace; shrink to hall, quoins/cornice returns/ram's-head arch.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/4/3.5/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Hall extent inside 827 m2 merged trace is inferred; shrunk 4-bay temple form, quoins, cornice returns and ram's-head/disc arch now read.
footprintProblem: merged
Regression check: No regression: 4 evenly spaced round-arched bays retained, regular openings, steep gable silhouette intact.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Form at/above bar but merged-trace identity-held stays HELD, footprint <3.
