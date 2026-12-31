---
nrhp_ref: '73001862'
name: Ephraim United Order Cooperative Building
state: utah
county: sanpete
city: Ephraim
address: Main and 1st North Sts.
gers_id: b7b7a830-56e9-4513-b97f-aa5c8ec69acf
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.5867164875
lat: 39.36138555
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001862
anchor:
  lon: -111.5867164875
  lat: 39.36138555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003b63a93f8ce55bc0377172bf43ae4340337dc04d90e55bc0fbb4e5b743ae4340aaded04a90e55bc04a02791b40ae43402954dc5d8ce55bc086be052340ae43402954dc5d8ce55bc0099d216640ae43403cb198228ae55bc0f15a536a40ae43403090b1248ae55bc0e9edcf4543ae434071033e3f8ce55bc001309e4143ae43403b63a93f8ce55bc0377172bf43ae4340
  bbox:
  - -111.5869326
  - 39.3613314
  - -111.5865561
  - 39.3614425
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

# 73001862 — Ephraim United Order Cooperative Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story oolite limestone co-op store 1871-72, gable front with arched lunette/sign panel, storefront below, second-floor hall windows, long side elevation with regular upper windows + lower openings, beehive/name signage (lettering not modelled). Photos p.1 viewed (corner, gable front + long side).

## Match decision

Score 90, point-in-footprint, 365 m2, margin 71; accepted. Trace 32.4x12.3 m; store modelled as long two-story block inset, rear additions omitted.
Anchor = footprint ring vertex-mean (-111.5867164875, 39.36138555),
never the NRHP point [-111.58669061499995, 39.361382312000046]. Footprint 365.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.4 m. Eave 7.4 m two-story, gable ridge 10.4 m from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 73001862 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Long two-story limestone co-op with gable front is right; arched lunette/sign panel and storefront are faint and side lower wall drops out in painter renders.
footprintProblem: none
Fix instructions: Enlarge lunette/sign panel, regularize side upper/lower openings, check side wall panels in depth-buffered viewer.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
