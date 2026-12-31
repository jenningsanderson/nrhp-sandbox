---
nrhp_ref: '80003949'
name: Johnson, Robert, House
state: utah
county: sanpete
city: Manti
address: 103 E. 300 North
gers_id: 683239d8-9065-45cd-871f-bef122a46d50
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63463759999999
lat: 39.270029575
eave_height_m: 6.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003949
anchor:
  lon: -111.63463759999999
  lat: 39.270029575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000f3455e69ce85bc003c5d9be91a24340f67585e39ee85bc0aac18fc591a24340de33b7e79ee85bc0b12e13ea8ea24340f7f186ea9ce85bc0757286e28ea243400f3455e69ce85bc003c5d9be91a24340
  bbox:
  - -111.6346988
  - 39.2699855
  - -111.6345764
  - 39.2700736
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

# 80003949 — Johnson, Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story stone hall-parlor house, one-story rear T original, oolite limestone coursed ashlar incised mortar, symmetrical three-over-three facade, cut-stone lintels/sills, gabled roof stone internal end-wall chimneys, large fireplaces. Photos p.1 viewed (three-over-three stone front).

## Match decision

Identity held: score 34.8 dist 5.2 m 101 m2 chosen by size convergence over near-tied 272 m2 merged candidate score 33.4 dist 6.6 m (margin only 1.4); merged trace rejected.
Anchor = footprint ring vertex-mean (-111.63463759999999, 39.270029575),
never the NRHP point [-111.63461903999996, 39.270120543000075]. Footprint 100.9 m2,
dist 5.2 m, score 34.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.3 m, total 8.9 m. Eave 6.3 m two-story, ridge 8.9 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: cut-stone lintels/sills both levels, stone end-wall chimney breasts with smaller chimneys, rear-T band; identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003949 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity held: chosen 101 m2 by size over near-tied 272 m2 merged candidate, margin only 1.4; cache does not prove identity. Three-over-three stone facade and rear T are good.
footprintProblem: unsure-match
Fix instructions: Verify identity against merged neighbour; add cut-stone lintels/sills and stone end-wall chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (chosen by size, margin 1.4 over merged neighbour) stays HELD; three-over-three stone facade/rear T and lintels/chimneys present, but upper windows render as half-height slits vs full upper sash in photo.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (chosen by size, margin 1.4 over merged neighbour) stays HELD; three-over-three stone facade/rear T and lintels/chimneys present, but upper windows render as half-height slits vs full upper sash in photo. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
