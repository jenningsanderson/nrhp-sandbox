---
nrhp_ref: '80003945'
name: Anderson, James, House
state: utah
county: sanpete
city: Fairview
address: 15 S. 200 East
gers_id: 18abc642-d450-4a08-bac7-ba44e36a27d6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.43482124545454
lat: 39.62789544545455
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003945.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003945.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003945
anchor:
  lon: -111.43482124545454
  lat: 39.62789544545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000004d0c6e10d2db5bc0597be9375dd04340062ffa0ad2db5bc0c9586dfe5fd04340a60fb809d2db5bc0814a4b9b60d043407097fdbad3db5bc052c6aea360d04340cfb63fbcd3db5bc099d4d00660d04340b7cdf9ced4db5bc01652d90b60d043404c8dd0cfd4db5bc0e110058e5fd043400f10278bd6db5bc0b18c68965fd04340ecac7191d6db5bc083e629615cd043402ebcdc71d4db5bc089eb18575cd043403addc36fd4db5bc07df5a7435dd043404d0c6e10d2db5bc0597be9375dd04340
  bbox:
  - -111.4349712
  - 39.627818
  - -111.4346947
  - 39.6279492
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003945 — Anderson, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story hall-parlor house facing west, yellow brick with red brick trim/marquetry corners + window/door arches, steep gable, corbelled ridge chimney, one-story rear T east, segmented bay north end, hipped front porch with spindled balcony + second-level front door, symmetrical three-opening facade with upper wall dormers, fan-bracketing in gables. Photos p.1 viewed (front, three dormers, porch balcony).

## Match decision

Assumptive identity held: nearest 15.5 m, score 24.5, 258 m2 oversize/merged trace 23.7x14.5 m; documented house modelled inset at hall-parlor scale, trace not filled. Next candidates 64/136 m2 fragments rejected.
Anchor = footprint ring vertex-mean (-111.43482124545454, 39.62789544545455),
never the NRHP point [-111.43500499099997, 39.62768302500007]. Footprint 258.3 m2,
dist 15.5 m, score 24.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.8 m. Eave 4.8 m, steep ridge 7.8 m, wall dormers full scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: dormers enlarged with windows/red-brick arch bands, spindled balcony rail, fan brackets, segmented north bay enlarged with paired windows, smaller corbelled chimney; house inset in merged trace, identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003945 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held: assumptive 15.5 m in 258 m2 oversize/merged trace; cache does not prove identity. Yellow brick with dark trim corners is good, but three dormers/porch balcony/segmented north bay are weak in opposite azimuth.
footprintProblem: merged
Fix instructions: Verify identity, keep house inset in merged trace; enlarge dormers, spindled balcony, segmented bay, red-brick marquetry.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 15.5 m in 258 m2 merged trace) stays HELD; enlarged dormers, spindled balcony, segmented north bay and yellow brick/dark corner trim good, rear addition still dominates opposite azimuth.
footprintProblem: merged
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 15.5 m in 258 m2 merged trace) stays HELD; enlarged dormers, spindled balcony, segmented north bay and yellow brick/dark corner trim good, rear addition still dominates opposite azimuth. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
