---
nrhp_ref: '80003942'
name: Greaves-Deakin House
state: utah
county: sanpete
city: Ephraim
address: 118 S. Main St.
gers_id: 290a7453-780f-48cb-9572-d50a5c568fc4
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.587561
lat: 39.357644
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003942
anchor:
  lon: -111.587561
  lat: 39.357644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b64ab0389ce55bc024456458c5ad4340236937fa98e55bc024456458c5ad4340236937fa98e55bc02e573f36c9ad4340b64ab0389ce55bc02e573f36c9ad4340b64ab0389ce55bc024456458c5ad4340
  bbox:
  - -111.58766
  - 39.357585
  - -111.587462
  - 39.357703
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

# 80003942 — Greaves-Deakin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story stone modified-temple house, T plan: central gable axis 2.5 stories with frame segmented bay first floor, gingerbread bargeboards + finial, two-story side wing 2/2 piercing upper openings breaking eaves with gablets, hipped porch over side front door, pedimented window heads. Photos p.1 viewed (gable front, bay, porch).

## Match decision

Score 90, point-in-footprint, 222 m2, margin 70; accepted. Trace 17x13 m fits T plan.
Anchor = footprint ring vertex-mean (-111.587561, 39.357644),
never the NRHP point [-111.58758752899996, 39.35759321900008]. Footprint 222.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.8 m. Side eave 6.4 m, central gable ridge 9.8 m 2.5-story.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 80003942 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Modified-temple T with central gable, side wing and hipped porch is convincing; frame segmented bay, gingerbread bargeboards/finial and gablets over upper openings are understated.
footprintProblem: none
Fix instructions: Enlarge segmented bay, add bargeboards/finial, gablets and pedimented heads.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
