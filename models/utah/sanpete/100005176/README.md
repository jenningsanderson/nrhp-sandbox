---
nrhp_ref: '100005176'
name: Cox Family Big House Complex
state: utah
county: sanpete
city: Manti
address: 98 North 100 West
gers_id: c053f9a7-e07c-43b6-bc31-30cd3d67dfbc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.6385772
lat: 39.266671375
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005176
anchor:
  lon: -111.6385772
  lat: 39.266671375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e25ef470dde85bc0a034d42824a24340b7634568dfe85bc0ac6cc43824a24340709dda74dfe85bc0ae92d96a20a243409b98897ddde85bc00d9b125a20a24340e25ef470dde85bc0a034d42824a24340
  bbox:
  - -111.6386387
  - 39.2666123
  - -111.6385157
  - 39.2667304
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005176 — Cox Family Big House Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Cox Family Big House: footprint 40x32 ft wide ends W/E, raised basement stone foundation, large attic nearly three stories, oolite limestone coursed rubble, dressed lintels/sills/water table, west intended facade, four wives' quarters each with outside entrance, fireplaces N/S walls, Greek Revival/Late Victorian. NPS Text/Photos PDFs not digitized (placeholder); Utah SHPO nomination PDF via search read for Section 7 summary (secondary/SHPO, labelled).

## Match decision

Assumptive identity held: nearest 8.9 m, score 31.1, 133 m2 vs documented 40x32 ft=119 m2; other candidates 98/88 m2 fragments rejected by size. Trace bbox 10.6x13.1 m rotated vs documented wide ends - orientation inference labelled.
Anchor = footprint ring vertex-mean (-111.6385772, 39.266671375),
never the NRHP point [-111.63859999999994, 39.26681000000008]. Footprint 132.8 m2,
dist 8.9 m, score 31.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.2 m. Eave 7.4 m raised basement+2 floors, ridge 10.2 m large attic nearly 3 stories.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: four outside entrances given hoods/columns/steps, dressed lintels, attic dormers for nearly-three-story attic, basement stone course, smaller end chimneys; identity/orientation still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 100005176 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity held: assumptive 8.9 m, NPS Text/Photos not digitized, SHPO summary only; cache does not prove identity. Model is a plain limestone gable box: four wives' outside entrances, raised basement and nearly-three-story attic do not read, orientation inferred.
footprintProblem: unsure-match
Fix instructions: Verify identity and orientation; add four entrances, raised stone basement/water table, dressed lintels, taller attic massing.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 8.9 m, NPS not digitized) not proven, stays HELD; raised basement, taller attic/dormer and multiple entrances improved but four wives' entrances/orientation remain inferred and a chimney element reads detached in az35.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 8.9 m, NPS not digitized) not proven, stays HELD; raised basement, taller attic/dormer and multiple entrances improved but four wives' entrances/orientation remain inferred and a chimney element reads detached in az35. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
