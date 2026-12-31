---
nrhp_ref: 85000252
name: Lewiston Tithing Office and Granary
state: utah
county: cache
city: Lewiston
address: 81 E. 800 South
gers_id: 304da774-9c12-4564-bce9-5dc68020e150
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.854541
lat: 41.9616355
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000252
anchor:
  lon: -111.854541
  lat: 41.9616355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4b46feeaff65bc0e95f92ca14fb4440dcf63deaaff65bc0765089eb18fb4440e75608abb1f65bc047ccecf318fb4440cf143aafb1f65bc0badbf5d214fb4440c4b46feeaff65bc0e95f92ca14fb4440
  bbox:
  - -111.854595
  - 41.961572
  - -111.854487
  - 41.961699
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 85000252 — Lewiston Tithing Office and Granary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1898 two-story brick Italianate tithing office box, long rectangular form, rectangular bay projecting from north half of west facade, low-pitch hip roof slight overhang, door to one side flanked by window, pair of windows above, brick string course dividing stories, hood over front door with spindle band on brackets, hood-shaped stone headers with keystones; granary (1905) second contributing building not modelled. Photo p.1 viewed (west facade, hip roof, hood).

## Match decision

Nearest 6.1 m, score 33.9 (just under 34), margin 5.6; 123 m2 fits 2-story box, assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.854541, 41.9616355),
never the NRHP point [-111.85464967499996, 41.961600573000055]. Footprint 123.4 m2,
dist 6.1 m, score 33.9, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 8.6 m. 2 stories + low hip from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Door hood+brackets+spindle band, aligned upper pair, rectangular sash with hood-header band (arched side windows removed), rhythm all elevations both floors, trim reduced. Identity still near-bar unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000252 Lewiston Tithing Office and Granary (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held; near-miss score does not prove; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Score 33.9 just under bar is not proof; door hood/spindle band missing, upper window pair misaligned, side windows arched vs hood headers.
footprintProblem: unsure-match
Fix instructions: Prove identity; add hood/brackets, align facade pair, stone hood headers/keystones.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3/3/4/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity near-miss unproven (score 33.9); door hood/spindle band tiny, upper pair rectangular where photo shows arched hood headers.
footprintProblem: unsure-match
Regression check: No regression: aligned upper pair and regular side rhythm; arched-to-rectangular change is simplification, not irregularity.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held stays HELD, footprint <3, openings/features only 3.
