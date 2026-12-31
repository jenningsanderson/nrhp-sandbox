---
nrhp_ref: 85000802
name: Logan Municipal Slaughterhouse
state: utah
county: cache
city: Logan
address: 265 N. 600 West
gers_id: d1a1691c-e908-4b04-ad25-6c84ab5d6fde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.85042901
lat: 41.73705795
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000802
anchor:
  lon: -111.85042901
  lat: 41.73705795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007cb031546af65bc0662fdb4e5bde444094dbf63d6af65bc0d520cced5ede4440790e1b1b70f65bc07c79a63c5fde44403864a82f70f65bc0c5ef5cce5bde4440624216b36ff65bc01ef3a6c75bde4440fc4bf7df6ff65bc0bd31a94654de4440e4c1717470f65bc0f9ed354e54de44400e58288870f65bc04897edf950de4440f9b770c56af65bc0cbbdc0ac50de4440700278b06af65bc0cf40762854de4440401f1b376bf65bc0763d2c2f54de4440cf94e70b6bf65bc0cb6a15585bde44407cb031546af65bc0662fdb4e5bde4440
  bbox:
  - -111.8506184
  - 41.736837
  - -111.8502345
  - 41.7372814
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000802 — Logan Municipal Slaughterhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1934 Logan Municipal Slaughterhouse: 2-story box-like yellow-brick structure, projecting office wing at one corner, flat roof, heavy projecting wooden cornice, massive chimney at corner of front wing, 1-story grey-brick addition. Photo p.1 viewed (packing plant, office wing, tall stack).

## Match decision

Point-in-footprint 1275 m2 score 90 but trace merges whole plant; historic block+office wing modelled in south portion, do not fill merged trace, identity_held.
Anchor = footprint ring vertex-mean (-111.85042901, 41.73705795),
never the NRHP point [-111.85046044499995, 41.736912621000045]. Footprint 1275.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name B. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 8.1 m. 2-story industrial block + stack from photo; flat roof kept flat.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Historic block+office shrunk in plant trace, heavy projecting cornice (accent, was beige band), grey-brick addition in roof-grey material, plant openings all elevations, stack cap. Block extent inferred; identity held.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000802 Logan Municipal Slaughterhouse (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held merged plant; stays HELD.

Final scores: 3/3/3/3/2 = 2.80
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: 1275.1 m2 whole-plant merged trace; office wing/stack present but openings invented-regular, grey-brick addition/cornice weak.
footprintProblem: merged
Fix instructions: Prove historic block extent; wooden cornice, addition material split, plant openings from photo.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic block extent inside 1,275 m2 whole-plant merged trace inferred; grey-brick addition in dark roof-grey reads too dark and plant openings are invented-regular.
footprintProblem: merged
Regression check: No regression: regular plant openings, stack/cap and office wing silhouette, flat roofs flat.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Merged identity-held stays HELD, footprint <3, mean below bar.
