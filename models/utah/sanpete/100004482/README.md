---
nrhp_ref: '100004482'
name: Candland, W.D., House
state: utah
county: sanpete
city: Mt. Pleasant
address: 123 North 100 West
gers_id: 573ebe0c-e3cf-4359-be2f-5327e7661c2c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4576829
lat: 39.548531716666666
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004482
anchor:
  lon: -111.4576829
  lat: 39.548531716666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005d797f724add5bc09600a19a37c6434032c687d94bdd5bc09c33a2b437c643402cd8a1f54bdd5bc05cc64d0d34c64340e0151cb949dd5bc0df1a33e433c64340a542869f49dd5bc0a8b3493437c643401bb803754add5bc0b4eb394437c643405d797f724add5bc09600a19a37c64340
  bbox:
  - -111.4577612
  - 39.5484586
  - -111.4576186
  - 39.548575
publishable: false
footprint_problem: unsure-match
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

# 100004482 — Candland, W.D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story central-block-with-projecting-bays Victorian Eclectic house 1904, east-facing, light brick, truncated pyramidal roof over gabled bays N/S/E/W, round-arched paired windows, three spindle-work porches, wrap-around front porch with round gazebo SE corner + pointed apex, balcony over south porch, two carved front doors, two ornamental chimneys. Photos PDF not digitized; Text Section 7 read in detail.

## Match decision

Assumptive identity held: nearest candidate 20.0 m west of NRHP point, score 20, 140 m2, 12.2x12.9 m convergent with central-block+bays size; next candidates 49-50 m rejected. Point appears offset to front yard/street.
Anchor = footprint ring vertex-mean (-111.4576829, 39.548531716666666),
never the NRHP point [-111.45743799999997, 39.54854800000004]. Footprint 139.7 m2,
dist 20.0 m, score 20.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.0 m. Eave 6.2 m (1.5-story bays), pyramidal top 9.0 m from text/photo proportion in nomination figures.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: gazebo pulled into SE corner with deck/apex finial tying wrap porch, east+south spindle rails/balcony, round-arched paired upper windows, banded smaller ornamental chimneys; identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 100004482 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity held: assumptive 20.0 m candidate, score 20, no digitized photos; cache does not prove identity. Model: central block/truncated pyramid and gazebo porch present, but gazebo reads detached in NW/SE azimuths and three spindle porches/balcony are thin.
footprintProblem: unsure-match
Fix instructions: Verify identity/address convergence first; then tie gazebo/wrap porch into SE corner, add round-arched paired windows, balcony and ornamental chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 20.0 m, no photos) not proven in cache, stays HELD despite gazebo now tied to wrap porch, balcony/spindle porches and arched paired windows reading well.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 20.0 m, no photos) not proven in cache, stays HELD despite gazebo now tied to wrap porch, balcony/spindle porches and arched paired windows reading well. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
