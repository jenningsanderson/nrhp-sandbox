---
nrhp_ref: '03000632'
name: Mortensen--Nelson House
state: utah
county: sanpete
city: Moroni
address: 291 East 100 South
gers_id: 98eebfa6-b13c-444c-a546-ebad0d679933
overture_version: 5
status: finished
held_reason: null
identity_held: false
lon: -111.578492
lat: 39.5237289
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000632
anchor:
  lon: -111.578492
  lat: 39.5237289
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007ade8d0505e55bc0a1b888940bc3434038a1100107e55bc0a1b888940bc3434038a1100107e55bc0b5bf588407c343407ade8d0505e55bc0b5bf588407c343407ade8d0505e55bc0a1b888940bc34340
  bbox:
  - -111.5785525
  - 39.5236669
  - -111.5784315
  - 39.5237909
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 03000632 — Mortensen--Nelson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-and-a-half-story brick double cross-wing house, stone foundation, south primary facade with centered cross-gable, doors on both floors centered beneath, one-over-one windows flanking, segmental-arch hoods, paired bracket cornice; east facade two gables with recessed porch between, west mirrored; rear cross-gable, historic chimney near rear ridge. Photos p.1 viewed (south cross-gable front).

## Match decision

Score 39.4, dist 0.6 m, 142 m2, margin 27.8; accepted. Trace 10.4x13.7 m fits cross-wing plan.
Anchor = footprint ring vertex-mean (-111.578492, 39.5237289),
never the NRHP point [-111.57851310099994, 39.523796668000045]. Footprint 142.4 m2,
dist 0.6 m, score 39.4, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.2 m. Eave 5.4 m, cross-gable ridge 8.2 m from photo (1.5-story + steep gables).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 03000632 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Double cross-wing massing and south cross-gable with stacked doors are right; brick baseColor is over-saturated red and east porch roof is a flat slab vs recessed porch in photo.
footprintProblem: none
Fix instructions: Desaturate brick toward photo tone, deepen east/west recessed porches, add segmental-arch hoods/bracket cornice.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
