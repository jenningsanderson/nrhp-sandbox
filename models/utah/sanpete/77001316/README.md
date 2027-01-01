---
nrhp_ref: '77001316'
name: Tuttle-Folsom House
state: utah
county: sanpete
city: Manti
address: 195 W. 300 North
gers_id: 7d0f71be-1b1e-406d-a8f4-f1a8a2169f76
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.6405244
lat: 39.2694681
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001316
anchor:
  lon: -111.6405244
  lat: 39.2694681
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000969d34c3fce85bc0a6272cf180a243408970dddeffe85bc0c49cfb0681a243408987e6f0ffe85bc00fa958eb7aa2434096b43dd5fce85bc0f13389d57aa24340969d34c3fce85bc0a6272cf180a24340
  bbox:
  - -111.6406214
  - 39.2693736
  - -111.6404274
  - 39.2695626
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001316 — Tuttle-Folsom House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Stone house built three stages pre-1890: original 1.5-story gabled south section, west front symmetrical central door flanked 6/6 windows, smaller 6/3 upper windows cutting cornice, old front porch with posts/brackets, later stone sections north/east, chimney north end. Photos p.1 viewed (gable front + porch ell).

## Match decision

Score 90, point-in-footprint, 337 m2, margin 74; accepted. Trace 16.7x20.9 m includes all stages; modelled as stepped stone volumes inset.
Anchor = footprint ring vertex-mean (-111.6405244, 39.2694681),
never the NRHP point [-111.64052608499998, 39.26954754700006]. Footprint 337.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.3 m, total 6.9 m. Eave 4.3 m original 1.5-story, ridge 6.9 m; later sections lower.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: three-stage hierarchy clarified (original tallest, north/east later sections lowered), west central door flanked windows with lintels, smaller upper windows cutting cornice incl. center, porch rail/brackets, stage cornice bands, smaller north chimney. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 77001316 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Three-stage stone volumes are present but read as muddled overlapping gables; west symmetrical facade, smaller upper windows cutting cornice and old front porch with brackets do not read clearly vs photo.
footprintProblem: none
Fix instructions: Clarify stage hierarchy/heights, west central door flanked 6/6 windows, upper 6/3 windows, porch posts/brackets, north chimney.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Three limestone stages and old porch present and footprint sound, but stage hierarchy/heights still read as muddled overlapping gables; west symmetrical central-door facade with smaller upper windows cutting cornice does not read clearly vs photo.
footprintProblem: none
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Three limestone stages and old porch present and footprint sound, but stage hierarchy/heights still read as muddled overlapping gables; west symmetrical central-door facade with smaller upper windows cutting cornice does not read clearly vs photo. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
