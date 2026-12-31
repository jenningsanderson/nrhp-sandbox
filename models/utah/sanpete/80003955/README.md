---
nrhp_ref: '80003955'
name: Wheelock, Cyrus, House
state: utah
county: sanpete
city: Mount Pleasant
address: 200 E. 100 North
gers_id: 89a63620-a95d-4e07-849d-b694f5b80dcd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.45125555
lat: 39.548501224999995
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003955.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003955.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003955
anchor:
  lon: -111.45125555
  lat: 39.548501224999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd378600e0dc5bc0573728ab33c6434034b09f0fe0dc5bc019cb4f0537c64340fd7964bde2dc5bc05559cae836c6434086014baee2dc5bc0fd05cc8d33c64340bd378600e0dc5bc0573728ab33c64340
  bbox:
  - -111.4513391
  - 39.5484483
  - -111.451172
  - 39.5485541
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003955 — Wheelock, Cyrus, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story adobe square-cabin house 18x15 ft faces west, gable roof, north-end stove chimney, symmetrical three-opening facade, exposed adobe, small lean-to rear + later one-story brick rear rooms + frame enclosure north. Photos p.1 viewed (front porch added, gable side).

## Match decision

Score 36.6, dist 3.4 m, 159 m2, margin 9.3; accepted. Trace 14.3x11.7 m includes rear additions; cabin+rear rooms modelled inset, not filling trace.
Anchor = footprint ring vertex-mean (-111.45125555, 39.548501224999995),
never the NRHP point [-111.45127000399998, 39.54841907100007]. Footprint 158.9 m2,
dist 3.4 m, score 36.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.1 m. Eave 3.9 m, ridge 6.1 m small square cabin.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: adobe cabin emphasized vs lower/darker later brick rear rooms, symmetrical west facade lintels, porch rail, frame-enclosure posts, reduced north stove chimney; inset in trace. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003955 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: 18x15 ft adobe square cabin is elongated by rear brick rooms/frame enclosure in 159 m2 trace; symmetrical three-opening west facade and front porch are weak, north stove chimney oversize.
footprintProblem: too-big
Fix instructions: Emphasize cabin volume vs later rear rooms, regularize west facade, reduce chimney, keep inset in trace.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 18x15 ft adobe square cabin still elongated by rear brick rooms/frame enclosure in 159 m2 trace (15.0 m overall); west three-opening facade/porch weak, north chimney oversize, detached shed-roof slab floats in az35.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: 18x15 ft adobe square cabin still elongated by rear brick rooms/frame enclosure in 159 m2 trace (15.0 m overall); west three-opening facade/porch weak, north chimney oversize, detached shed-roof slab floats in az35. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
