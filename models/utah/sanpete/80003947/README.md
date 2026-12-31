---
nrhp_ref: '80003947'
name: Bessey, Anthonv W., House
state: utah
county: sanpete
city: Manti
address: Off U.S. 89
gers_id: 47e18f9a-144f-4f34-96e8-4b22699b7521
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.643237475
lat: 39.271692375
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003947.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003947.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003947
anchor:
  lon: -111.643237475
  lat: 39.271692375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c69569ea2be95bc0592a148ec5a24340381268b029e95bc0592a148ec5a24340381268b029e95bc005680014c8a2434090f5d4ea2be95bc070a82913c8a24340c69569ea2be95bc0592a148ec5a24340
  bbox:
  - -111.6433055
  - 39.2716539
  - -111.6431695
  - 39.2717309
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003947 — Bessey, Anthonv W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story square-cabin stone house 22x17 ft, oolite limestone coursed ashlar facade, simple gable, stone north fireplace/chimney, asymmetrical facade central door windows only north side + half window above, blank south of door, one-story plastered adobe rear west room gabled. Photos p.1 viewed (asymmetrical facade + gable end).

## Match decision

REASSIGNED identity held: point-in candidate 359 m2 rectangle 26x14.4 m rejected oversize/merged vs documented 22x17 ft + rear room (~55 m2); chosen 100 m2 candidate 15.3 m north, 11.7x8.5 m, convergent with house+rear room. Duplicate/merged trace flagged.
Anchor = footprint ring vertex-mean (-111.643237475, 39.271692375),
never the NRHP point [-111.64321034299996, 39.271515167000075]. Footprint 99.7 m2,
dist 15.3 m, score 24.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.3 m, total 6.9 m. Eave 4.3 m, ridge 6.9 m 1.5-story square cabin.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: asymmetrical facade kept/enforced (windows only north of door, blank south), stone north fireplace breast + smaller seated chimney, plastered adobe rear distinguished, lintels; reassignment identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003947 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held: reassigned 15.3 m north after rejecting point-in 359 m2 merged rectangle; cache does not prove identity. Asymmetrical facade (windows only north of door, blank south) and 22x17 ft square-cabin scale are not clear; chimney oversize/floating read.
footprintProblem: unsure-match
Fix instructions: Verify reassignment; enforce asymmetrical piercing, stone north fireplace/chimney scale, plastered adobe rear room distinction.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity-held (reassigned 15.3 m candidate) not proven, stays HELD; asymmetrical piercing and rear adobe room clearer, but model is wider/lower than tall stone square cabin in photo and chimney remains oversize.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (reassigned 15.3 m candidate) not proven, stays HELD; asymmetrical piercing and rear adobe room clearer, but model is wider/lower than tall stone square cabin in photo and chimney remains oversize. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
