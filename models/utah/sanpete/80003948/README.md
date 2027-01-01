---
nrhp_ref: '80003948'
name: Billings-Hougaard House
state: utah
county: sanpete
city: Manti
address: 95 E. 300 North
gers_id: 4a905a1f-1ac5-46e0-a4b0-d66921f7514f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63665819
lat: 39.27006022
eave_height_m: 4.2
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003948
anchor:
  lon: -111.63665819
  lat: 39.27006022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000080434d99c0e85bc088c90a348ea24340e0b07e7dbee85bc0bd5296218ea2434010351b75bee85bc033abd27190a2434034c97eccbde85bc0216ef36b90a24340c36c5dc5bde85bc020f2f16492a24340510da084bee85bc0322fd16a92a24340c86eb081bee85bc0f686b13b93a243403f575bb1bfe85bc08541994693a24340c8f54ab4bfe85bc08b321b6492a2434009cb338ac0e85bc0c7eea76b92a2434080434d99c0e85bc088c90a348ea24340
  bbox:
  - -111.6367553
  - 39.2699625
  - -111.6365827
  - 39.2701195
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 80003948 — Billings-Hougaard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Adobe hall-parlor house faces south 30x18 ft, 1.5 stories two-over-two, one-story adobe rear T north, frame porches both sides of T (west enclosed), unsheathed adobe, yellow-brick gable-end fireplaces corbelled, limestone lintels/sills, symmetrical three-bay facade half-height upper windows, shallow Greek Revival roof cornice returns. Photos p.1 viewed (three-bay front, half windows, end chimneys).

## Match decision

Assumptive identity held: nearest 9.9 m, score 30.1, 200 m2 T-shaped outline convergent (protrusion = rear T) vs northern rectangle 195 m2 and 49 m2 fragment; trace oversize vs 30x18 ft+T, house modelled inset.
Anchor = footprint ring vertex-mean (-111.63665819, 39.27006022),
never the NRHP point [-111.63659050899997, 39.27019989300004]. Footprint 199.6 m2,
dist 9.9 m, score 30.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.5 m. Eave 4.2 m, shallow ridge 6.5 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: open frame porches both sides of rear T with rails (west no longer solid enclosed block), limestone lintels, Greek Revival cornice returns, smaller end chimneys; inset, identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003948 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity held: assumptive 9.9 m, score 30.1, T trace convergent but oversize vs 30x18 ft + rear T; cache does not prove identity. Three-bay facade, half-height upper windows and end chimneys are good.
footprintProblem: unsure-match
Fix instructions: Verify identity; keep inset, add frame porches both sides of rear T, limestone lintels, Greek Revival cornice returns.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 9.9 m, oversize T trace) stays HELD; three-bay facade, half-height upper windows, end chimneys, rear-T porches and lintels good, wall palette now tan-brown rather than pale limestone.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 9.9 m, oversize T trace) stays HELD; three-bay facade, half-height upper windows, end chimneys, rear-T porches and lintels good, wall palette now tan-brown rather than pale limestone. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
