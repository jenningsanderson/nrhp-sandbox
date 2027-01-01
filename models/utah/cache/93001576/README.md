---
nrhp_ref: 93001576
name: Ewing, Samuel and Lana, House
state: utah
county: cache
city: Smithfield
address: 107 S. 100 East
gers_id: 05f45a4f-497b-40a9-ac35-3921224b47e5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.8302811
lat: 41.83372017
eave_height_m: 4.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001576
anchor:
  lon: -111.8302811
  lat: 41.83372017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005a492bbe21f55bc09bba3ce7b8ea4440831ec59423f55bc0723b8fe5b8ea4440831ec59423f55bc09c5e189fb8ea444070de495524f55bc0079f419eb8ea444011bf075424f55bc04f858950b6ea44408335cea623f55bc0e4446051b6ea4440b8d562a623f55bc05ca90c88b5ea444030ca7dbc21f55bc08528ba89b5ea44405a492bbe21f55bc09bba3ce7b8ea4440
  bbox:
  - -111.8303426
  - 41.8336649
  - -111.8301841
  - 41.8337678
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 93001576 — Ewing, Samuel and Lana, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1904 Queen Anne cottage, one-story frame on tall stone foundation (plastered/scored ashlar N+E), central block with projecting bays, main entry in square tower facing east onto wrap porch (lathe-turned columns, bargeboard), smaller rear porch north, large pyramidal main roof with gables over bays, entry tower steep hip roof flared eaves on brackets, low hip porch roofs, brick chimney east gable. Photo p.1 viewed (tower, wrap porch, gables).

## Match decision

Point-in candidate 139 m2 elongated 21.9x6.6 m rejected: shape contradicts cottage plan; reassigned to house-class 136 m2 footprint 12.9 m south (13.1x11.4 m, size/form convergence), identity_held.
Anchor = footprint ring vertex-mean (-111.8302811, 41.83372017),
never the NRHP point [-111.83030623999997, 41.83388403300006]. Footprint 136.3 m2,
dist 12.9 m, score 27.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.8 m. One story on tall foundation + tower roof from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Square entry tower with flared hip+brackets, bay gables N/S, wrap porch columns, rear porch, openings all elevations, foundation band thin. Identity reassignment still unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 93001576 Ewing, Samuel and Lana, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held reassignment unproven; stays HELD.

Final scores: 3/2/3/4/2 = 2.80
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Reassignment from point-in elongated 21.9x6.6 m candidate to 12.9 m house is form convergence only; tower/porch massing jumbled, openings sparse.
footprintProblem: unsure-match
Fix instructions: Prove identity; square entry tower with flared hip, wrap porch columns/bargeboard, bay gables.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Reassignment from elongated point-in candidate is form convergence only; square tower/flared hip, wrap porch and bay gables now read but orientation inferred.
footprintProblem: unsure-match
Regression check: No regression: regular openings, tower/porch silhouette matches photo, rear porch added.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held stays HELD, footprint <3 despite form above bar.
