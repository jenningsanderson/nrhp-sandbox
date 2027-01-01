---
nrhp_ref: '79002509'
name: Staker, Alma, House
state: utah
county: sanpete
city: Mount Pleasant
address: 81 E. 300 South
gers_id: 5b0e9ddb-1b3e-4740-b1e0-e396a3fae8d8
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.45382
lat: 39.5426285
eave_height_m: 4.5
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002509
anchor:
  lon: -111.45382
  lat: 39.5426285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000be5b6ace0bdd5bc0e8cbc12275c54340b853df9e0cdd5bc023884e2a75c54340be6fd7a60cdd5bc0a786472c73c543400182dec009dd5bc0e314c20f73c543407ee8ddb309dd5bc06abe4a3e76c5434041de61c90bdd5bc0f373435376c54340be5b6ace0bdd5bc0e8cbc12275c54340
  bbox:
  - -111.4538972
  - 39.5425739
  - -111.4537172
  - 39.5426735
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 79002509 — Staker, Alma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Adobe temple-form/upright-and-wing house facing south: central 1.5-story gabled unit two rooms deep flanked by one-story side wings, symmetrical massing/piercing, shallow gables pedimented returns, moulded cornice wide frieze, front porches on side wings with milled posts, rear T/granary omitted. Photos p.1 viewed (central gable + wing).

## Match decision

Score 37.5, dist 2.5 m, 146 m2, margin 12; accepted. Trace 15.5x11 m fits temple+ wings.
Anchor = footprint ring vertex-mean (-111.45382, 39.5426285),
never the NRHP point [-111.45379241099994, 39.54255240700007]. Footprint 146.0 m2,
dist 2.5 m, score 37.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.5 m, total 7.3 m. Central eave 4.5 m ridge 7.3 m; wings eave 3.4 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 79002509 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Temple-form central gable flanked by one-story wings and wing porches are right; symmetrical piercing and pedimented returns/moulded cornice are faint, rear wing blank.
footprintProblem: none
Fix instructions: Regularize symmetrical openings, add shallow-gable pedimented returns, wide frieze, milled porch posts.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
