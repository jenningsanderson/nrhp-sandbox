---
nrhp_ref: '76001835'
name: Faux, Jabez, House And Barn
state: utah
county: sanpete
city: Moroni
address: UT 132
gers_id: fb8d7f8a-31b1-49f0-9711-16872191b737
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.590828525
lat: 39.533082925
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001835
anchor:
  lon: -111.590828525
  lat: 39.533082925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004eb6813bd0e55bc095cc560339c44340aef204c2cee55bc0249babe639c44340362f9809d0e55bc0f8c19e1b3fc443400c93a982d1e55bc0feb220393ec443404eb6813bd0e55bc095cc560339c44340
  bbox:
  - -111.5909125
  - 39.5329899
  - -111.5907445
  - 39.5331759
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001835 — Faux, Jabez, House And Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story stone/brick residence, rectangular plan, broadside west entry, full-length one-story front porch, symmetrical front central door flanked by windows + three upper windows, segmental-arch bays, 1/1 sash, bracket cornice, scalloped bargeboards, end chimneys, rear one-story addition+porch; barn also listed (not modelled). Photos p.1 viewed (front porch + gable end).

## Match decision

Assumptive identity held: two equal 156 m2 candidates (house+barn pair); chosen northern 20.3 m, score 19.7, as house by proximity/frontage, southern 26.1 m rejected as likely barn. Identity held explicitly.
Anchor = footprint ring vertex-mean (-111.590828525, 39.533082925),
never the NRHP point [-111.59098124199994, 39.53287953500006]. Footprint 155.7 m2,
dist 20.3 m, score 19.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.0 m. Eave 6.4 m two-story, ridge 9.0 m from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: wall tone lightened to stone/brick read, segmental-arch heads, stepped scalloped bargeboards on front gable, porch spindle rail, rear porch, smaller end chimneys; house-vs-barn identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 76001835 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held: two equal 156 m2 house/barn candidates, chosen northern at 20.3 m; cache does not prove house vs barn. Model front porch/symmetrical front are plausible, wall tone is muddy stone/brick mix.
footprintProblem: unsure-match
Fix instructions: Verify house vs barn by frontage/address; then refine segmental-arch bays, bracket cornice, scalloped bargeboards, end chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity-held (house vs barn candidate unresolved) stays HELD; symmetrical front, full porch, end chimneys and bracket/scallop eave detail present, wall tone still muddy and eave ornament reads as dotted regression at render scale.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (house vs barn candidate unresolved) stays HELD; symmetrical front, full porch, end chimneys and bracket/scallop eave detail present, wall tone still muddy and eave ornament reads as dotted regression at render scale. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
