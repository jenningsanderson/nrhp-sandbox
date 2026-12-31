---
nrhp_ref: 09000311
name: McCullough-Price House
state: arizona
county: maricopa
city: Chandler
address: 300 S. Chandler Village Dr.
gers_id: c8a71b7c-10bd-4320-b1ba-cbf7da6dd08b
overture_version: 1
status: finished
held_reason: null
lon: -111.90251009
lat: 33.29787342
eave_height_m: 4.3
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000311
sculpt: sculpt.py
anchor:
  lon: -111.90251009
  lat: 33.29787342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000a90716d1c0f95bc0c856e1e01ca6404080b67af3c0f95bc0c5b4caa722a64040af963b33c1f95bc0dcf698a322a64040f673af38c1f95bc07d02cd8c23a64040fc8c0b07c2f95bc0c4c8378023a64040ea663513c2f95bc0583a1f9e25a64040145caca8c1f95bc0ff36d5a425a640400236d6b4c1f95bc069290fc127a640409662a29cc3f95bc0e67805a227a6404072e8e390c3f95bc0e7c6f48425a64040d27def25c3f95bc08ec3aa8b25a6404007077b13c3f95bc0b31bc75922a640408bba206cc2f95bc0ad16d86322a64040257fe662c2f95bc04ee6c4c320a640407f99396ec2f95bc0ba26eec220a640400821205fc2f95bc07f2e1a321ea64040ea7aa2ebc2f95bc01af3df281ea64040499ae4ecc2f95bc00812256b1ea64040f553d279c3f95bc0a3d6ea611ea6404096349078c3f95bc0afb2b6291ea6404090fef224c4f95bc020f8ce1e1ea64040a23bd22ac4f95bc06700b90e1fa6404036f80cf2c4f95bc01a074d011fa64040b35e0ce5c4f95bc033970ae01ca64040c5b59036c4f95bc05611c9eb1ca64040ddf75e32c4f95bc0156af2391ca64040d2246717c2f95bc080d82d5d1ca640409163eb19c2f95bc03fa1e8cb1ca64040a90716d1c0f95bc0c856e1e01ca64040
  bbox:
  - -111.9026456
  - 33.2977364
  - -111.9023936
  - 33.2980882
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000311 — McCullough-Price House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1938 Pueblo Revival one-story stuccoed brick, L plan ~77x125ft, 3308sqft, flat roof tapered parapets, raised central pavilion ~14ft with lower N/S projections ~11.5ft, offset entry with diamond-window door and cast-concrete/desert-stone surround with hieroglyph panel, paired steel casements with zigzag cast lintels, ornamental vigas along facade, rear bedroom ell, north service wing/garage recessed 25ft, small tapered chimney on south wall of bedroom wing. Text read with figures; Photos PDF not digitized.

## Match decision

Chosen GERS `c8a71b7c-10bd-4320-b1ba-cbf7da6dd08b` v1, score 37.8, dist 2.2 m,
area 424.0 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 12.8.
score37.8 dist2.2m area424m2 bbox23.4x38.9m matches documented 77x125ft (23.5x38.1m) L plan; margin 12.8.
Anchor = footprint ring vertex-mean (-111.90251009, 33.29787342), never the NRHP point
(-111.90237273399998, 33.29782738400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.85, 0.78, 0.64] / roof [0.62, 0.55, 0.46] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 4.3 m / total 4.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09000311 McCullough-Price House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read with figures; Photos PDF not digitized, text/figures-only judgement.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Paired steel casements with zigzag cast lintels are simplified to single dark openings, and the hieroglyph entry panel is reduced to a disc over the door
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

L plan extent matches the documented 77x125 ft footprint, raised central pavilion (4.3 m) over lower ranges (3.5 m) matches the 14 ft/11.5 ft heights, flat tapered-parapet roofs, ornamental vigas, entry surround, rear ell, north service/garage wing with garage doors and small chimney are all present. Stucco palette/TEXTURE (renderer-ignored) with pale flat roofs is correct; dark glass only accent.

## Regression + detail check

Regression/detail: vigas, chimney, entry surround and parapets are evidenced; openings regular and on wall planes, no floating/bowtie openings, no unevidenced features. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
