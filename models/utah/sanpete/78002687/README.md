---
nrhp_ref: '78002687'
name: Anderson, Niels Ole, House
state: utah
county: sanpete
city: Ephraim
address: 306 S. 100 East
gers_id: 74a805b3-87c0-4b1e-b5b4-164cbc6639e9
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.58454925
lat: 39.35426165
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002687
anchor:
  lon: -111.58454925
  lat: 39.35426165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077103b5368e55bc0b48aa3175aad4340f3e32f2d6ae55bc0840607205aad4340f3e32f2d6ae55bc080b163c856ad43405fce6c5768e55bc080b163c856ad434077103b5368e55bc0b48aa3175aad4340
  bbox:
  - -111.5846055
  - 39.3542109
  - -111.5844925
  - 39.3543129
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002687 — Anderson, Niels Ole, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story fired-brick east section c.1868 broadside east symmetrical central door flanked windows, Greek Revival lintels, corbelled/denticulated brick cornice, low gable, two small windows each gable end; plainer adobe west addition c.1880 faces north with porch at nexus, cement-block chimney west wall. Photos p.1 viewed (east broadside).

## Match decision

Score 90, point-in-footprint, 109 m2, margin 83; accepted. Trace 9.7x11.3 m fits two sections.
Anchor = footprint ring vertex-mean (-111.58454925, 39.35426165),
never the NRHP point [-111.58454205099997, 39.35427453900007]. Footprint 108.7 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.6 m. Eave 4.2 m, low-pitch ridge 6.6 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: fired-brick east (desaturated red) vs plainer cream adobe west differentiated, Greek Revival lintels, denticulated cornice, nexus porch at east door, smaller cement-block chimney. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 78002687 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: East brick section and west adobe addition are modelled in one muddy palette, so the two-section identity is lost; east symmetrical broadside and Greek Revival lintels/corbelled cornice are weak, chimney oversize.
footprintProblem: none
Fix instructions: Differentiate fired-brick east vs plainer adobe west, regularize east central-door facade, add denticulated cornice and nexus porch.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: East fired-brick vs west adobe now differentiated and nexus porch present, footprint sound, but brick is red-brown vs documented gray/mud brick and east symmetrical central-door broadside/Greek Revival lintels read weakly.
footprintProblem: none
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: East fired-brick vs west adobe now differentiated and nexus porch present, footprint sound, but brick is red-brown vs documented gray/mud brick and east symmetrical central-door broadside/Greek Revival lintels read weakly. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
