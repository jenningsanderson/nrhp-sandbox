---
nrhp_ref: '100004223'
name: Pectol-Works House
state: utah
county: sanpete
city: Manti
address: 96 West 400 North
gers_id: 32e4b16f-10a2-4558-bbc7-1486c9975b04
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.63859144166666
lat: 39.27149919166667
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004223
anchor:
  lon: -111.63859144166666
  lat: 39.27149919166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000349c3237dfe85bc0f70082dec0a24340ab70708edfe85bc020802fe0c0a243409f4f8990dfe85bc09255b6b4bfa24340ffe49425dfe85bc068d608b3bfa2434029644227dfe85bc099ea138abea24340ad79443bdde85bc0c86eb081bea24340fa5ba736dde85bc03219332ec1a243405fc2572adee85bc085178e31c1a243409462ec29dee85bc008f6a974c1a24340e113a1c7dee85bc0c7342e77c1a24340ac730cc8dee85bc04a5b012ac1a243406a3cc736dfe85bc073daae2bc1a24340349c3237dfe85bc0f70082dec0a24340
  bbox:
  - -111.6386453
  - 39.2714388
  - -111.6385018
  - 39.2715291
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004223 — Pectol-Works House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story stone temple-form wing 20x31 ft, narrow gable end south to 400 North, symmetrical facade central door flanked by windows, two upper gable windows, wide cornice returns, pedimented headers; adobe cross wing east 16x12 ft set back, door+window south, chimney east end; lean-to north. Photos PDF not digitized; Text Section 7 read.

## Match decision

Score 90, point-in-footprint, 103 m2, margin 69.6; accepted. Duplicate-GERS claim by 77001315 rejected there (wrong nomination address, true Patten site a block south); this GERS is Pectol-Works.
Anchor = footprint ring vertex-mean (-111.63859144166666, 39.27149919166667),
never the NRHP point [-111.63856725499994, 39.27144974300006]. Footprint 102.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.4 m. Eave 3.9 m, temple gable ridge 6.4 m (1.5-story, 20 ft gable width).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 100004223 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Stone temple-form south gable, symmetrical door/windows and adobe east cross-wing are convincing; chimneys are oversize and pedimented headers/cornice returns are faint. No digitized photos.
footprintProblem: none
Fix instructions: Reduce chimney bulk, add pedimented headers and wide cornice returns; keep point-in footprint.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
