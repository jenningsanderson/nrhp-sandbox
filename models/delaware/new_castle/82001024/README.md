---
nrhp_ref: '82001024'
name: St. Hedwig's Roman Catholic Church
state: delaware
county: new_castle
city: Wilmington
address: Linden and S. Harrison Sts.
gers_id: bba79124-1581-44f8-99e2-e00d4ea8b474
overture_version: 3
status: finished
lon: -75.56591905263157
lat: 39.740272278947366
eave_height_m: 10.0
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001024
anchor:
  lon: -75.56591905263157
  lat: 39.740272278947366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000007f935cb436e452c0c584e2d8c4de4340a1ed3d0139e452c0e8548db9c6de43401e99582a39e452c0534dff48c7de4340fa60191b3ae452c052335afdc7de4340ed670cce3be452c0c6a4bf97c2de43405ead24c33be452c0a344a6d7c1de434065e3c1163be452c0afc44d57c1de4340761a69a93ce452c082c8224dbcde434030bc92e439e452c0f45b2a25bade4340cb9d996038e452c063337678bede43400718a76b37e452c052103cbebdde4340d232f73537e452c02777e970bede434079a576d036e452c0c2df8a1fbede43402bda1ce736e452c046065ed2bdde4340f79e80dc34e452c0d5986b2cbcde43406389bd0633e452c0148abeccc1de4340e5924f3434e452c0fcb781f1c2de4340446adac534e452c04eca49cdc3de43408b86318e36e452c04e96ff35c5de43407f935cb436e452c0c584e2d8c4de4340
  bbox:
  - -75.5662025
  - 39.7400557
  - -75.5656144
  - 39.7404782
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001024 — St. Hedwig's Roman Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

"late Gothic Revival architecture rendered in soft gray brick ... with details in limestone and decorative tan and gray brick corbelling"; "cruciform, with the apse at the eastern end and short transepts"; "three double doors flanked by 80' spires"; "large pointed window in each transept and the rose window over the entrance"; close buttresses, rusticated basement. Photos 1-6 viewed: twin tall spires with pinnacles, rose window, triple portal, transept gable + small fleche, lancet side windows, attached rectory at side (not modelled).

## Match decision

Top candidate accepted: name-sim 0.96, point-in-footprint, score 113.9. FOOTPRINT PROBLEM: merged footprint (1258.9 m2) includes attached rectory/parish lobes south and north-east of the church rectangle; modelled church only (west rectangle + transept + apse), lobes flagged not modelled. Chosen GERS bba79124-1581-44f8-99e2-e00d4ea8b474 v3, score 113.9, dist 0.0 m, area 1258.9 m2, Overture height 10.17801284790039, name "Saint Hedwig's Roman Catholic Church", evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.96 'Saint Hedwig's Roman Catholic Church'"]. NRHP point [-75.56579004499997, 39.740256319000025] (never the anchor). Anchor = footprint ring vertex-mean (-75.56591905263157, 39.740272278947366), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: Cruciform nave/transept/apse, twin front towers with tall spires and pinnacles, rose window, triple gothic portals, lancet bays, buttresses, crossing fleche.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: Nave eave 10.0 m, ridge 15.0 m; twin spires 80 ft = 24.4 m per nomination text (total). Overture height 10.18 m approx nave eave.
Uncertainties: Transept projection and apse shape approximated inside merged footprint; rectory/parish lobes excluded; spire cross finials simplified. Unseen elevations follow the documented bay rhythm.

## Stage 5 fix (NF17)
Judge largest discrepancy addressed: the oversized rectangular basement plinth slab (u -26..15.6, v -2.2..14.3, cream trim) is replaced by a tight cruciform rusticated plinth hugging nave, twin-tower front, transepts and apse separately (0.9 m, wall material), so the church reads distinct from the rectory/parish lobes of the merged footprint and no terrace slab bridges to them. Related: rose window narrowed 3.4 m to 2.4 m so it fits the front gable wall between the towers. Regression check: no new features, openings unchanged otherwise, silhouette unchanged. Rendered with pipeline/render_gltf_png.py and viewed: plinth now steps with the cruciform plan, no slab across the nave side. candidate.gltf == rounds/stage-5.gltf (cmp). Still HELD pending re-judge; merged-footprint approximation remains.

## Judge reviews

# Judge review — 82001024 (NJ17, separate critical judge)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Merged footprint: church modelled inside a footprint that also contains rectory/parish lobes, with an oversized rectangular basement plinth slab.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — name-sim 0.96 'Saint Hedwig's Roman Catholic Church', point-in-footprint, twin-spire cruciform form matches photos. Massing: nave/transept/apse, twin towers to the documented 80 ft (24.4 m) spires, crossing fleche and buttresses are recognizable; deducted for square pyramid spires vs cross-gable/octagonal spires with clocks, rose disc wider than the front gable wall between towers, and the plinth slab extending as a terrace. Openings: triple gothic portals, rose, tower and nave lancets and large transept windows present and regular. Materials: brick texture avg ~(0.56,0.50,0.44) is warm tan-grey rather than soft gray brick; cream trim for limestone and dark slate roof are plausible. Footprint: merged — rectory/parish lobes correctly excluded from the model but transept/apse placement inside the merged outline is approximated.

## Re-judge — 82001024 (NR14, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Square pyramid spires without clocks vs the slender octagonal spires in Photos 1-2, inside a merged footprint whose rectory/parish lobes are excluded.
footprintProblem: merged

Stage-5 candidate (== rounds/stage-5.gltf, cmp verified) rendered with pipeline/render_gltf_png.py into judge-scratch-NR14/ and compared with cache-NC16 nomination photos/text and the prior JUDGE.md; renderer ignores wall texture, so materials scored from sculpt palette WALL [0.58,0.52,0.46] brick / ROOF [0.32,0.33,0.36] / trim [0.88,0.83,0.72]. Fix verified, no regression: the cream terrace slab bridging toward the rectory/parish lobes is gone, replaced by a tight 0.9 m cruciform rusticated plinth stepping with nave, twin-tower front, transepts and apse, and the rose window narrowed to 2.4 m now fits the front gable wall between the towers; openings/silhouette otherwise unchanged (the diagonal nave-wall shading wedge is pre-existing in stage-3, not a stage-5 regression). Identity confident: name-sim 0.96, point-in-footprint, twin-spire cruciform form matches photos. Massing 3.5: nave/transept/apse, 80 ft twin spires, fleche and buttresses recognizable, deducted for square spire form and approximated transept/apse inside the merged outline. Openings 4.0: triple gothic portals, fitted rose, tower and nave lancets, large transept and apse windows all present and regular. Features 3.5, materials 3.5 (warm tan-grey brick vs documented soft gray, limestone trim and dark slate plausible). Footprint 3.0: merged — lobes correctly excluded but placement inside the merged outline remains approximated; meets the >=3 floor, mean 3.6 passes.
