---
nrhp_ref: '80003943'
name: Hansen, Hans A., House
state: utah
county: sanpete
city: Ephraim
address: 75 W. 100 North
gers_id: 1426de66-8c24-4fd8-a4c6-43806a9a76dc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.588532875
lat: 39.3612295
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003943
anchor:
  lon: -111.588532875
  lat: 39.3612295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000789cfddcabe55bc0f2f0f9bc3dae43400d5cd4ddabe55bc08227e3ce3bae43401b13622ea9e55bc0c4e85ecc3bae434050b3f62da9e55bc034b275ba3dae4340789cfddcabe55bc0f2f0f9bc3dae4340
  bbox:
  - -111.5886149
  - 39.3611999
  - -111.5884509
  - 39.3612591
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003943 — Hansen, Hans A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story adobe central-passage house facing north, plastered scored as ashlar (now plain plaster), three facade wall dormers, symmetrical 3-over-5 piercing, two corbelled brick gable chimneys + internal flue, one-story rear T adobe extension south, pedimented window heads, front porch/balcony. Photos p.1 viewed (north front, three dormers, porch balcony).

## Match decision

Assumptive identity held: nearest 19.6 m, score 20.4, 92 m2, 14.1x6.5 m main-block fragment (rear T absent); 479 m2 candidate rejected oversize. Rear T modelled south of fragment, flagged.
Anchor = footprint ring vertex-mean (-111.588532875, 39.3612295),
never the NRHP point [-111.58831563299998, 39.36137410400005]. Footprint 91.8 m2,
dist 19.6 m, score 20.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6 m, ridge 7.6 m, wall dormers full scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: pedimented window heads, dormer windows, corbel bands on smaller gable chimneys, rear-T cornice band (rear T kept south of fragment, flagged); identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003943 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity held: assumptive 19.6 m, 92 m2 main-block fragment, rear T absent from trace; cache does not prove identity. Three wall dormers, 3-over-5 piercing and porch/balcony are good.
footprintProblem: too-small
Fix instructions: Verify identity; keep rear T south of fragment flagged, add corbelled gable chimneys and pedimented heads.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 19.6 m, 92 m2 main-block fragment, rear T absent from trace) stays HELD; three wall dormers, 3-over-5 piercing, porch/balcony and corbelled chimneys match photo well.
footprintProblem: too-small
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 19.6 m, 92 m2 main-block fragment, rear T absent from trace) stays HELD; three wall dormers, 3-over-5 piercing, porch/balcony and corbelled chimneys match photo well. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
