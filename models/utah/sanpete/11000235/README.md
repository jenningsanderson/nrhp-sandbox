---
nrhp_ref: '11000235'
name: Poulsen--Hall House
state: utah
county: sanpete
city: Manti
address: 90 S. 100 East
gers_id: d9382c30-8b72-4090-8474-258795f48170
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.6362888
lat: 39.264341325
eave_height_m: 4.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000235
anchor:
  lon: -111.6362888
  lat: 39.264341325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002b8fc93db8e85bc0753a90f5d4a14340e9b6442eb8e85bc0095053cbd6a14340a7d887abb9e85bc0f74086e9d6a14340e8b00cbbb9e85bc0f8ea9914d5a143402b8fc93db8e85bc0753a90f5d4a14340
  bbox:
  - -111.6363361
  - 39.2643115
  - -111.6362415
  - 39.2643711
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000235 — Poulsen--Hall House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story oolite limestone temple-form south wing c.1876 + one-story north single-cell wing, brick/stucco NW lean-to, wrap-around porch/balcony (1990s), rear dormer, dark asphalt shingles, corbelled brick chimney south wing, narrow raking cornices. Photos PDF not digitized; Text Section 7 read.

## Match decision

Score 90 point-in-footprint but trace is fragment 49 m2, 8.2x6.6 m (south wing only); north wing/lean-to absent from trace. Identity held for footprint completeness; documented ell modelled extending north of fragment, flagged.
Anchor = footprint ring vertex-mean (-111.6362888, 39.264341325),
never the NRHP point [-111.63624780299995, 39.26434462900005]. Footprint 48.6 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.0 m, total 6.5 m. Eave 4.0 m south wing, ridge 6.5 m 1.5-story temple form.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: roof palette fixed saturated blue -> dark neutral asphalt [0.23,0.22,0.21], wrap porch extended across south front with balcony rail return, second rear dormer, north-wing band, smaller corbelled chimney; fragment/identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 11000235 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/3/2/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity/footprint held: point-in trace is only 49 m2 south-wing fragment, north wing/lean-to absent. Palette defect: roof baseColor [0.25,0.30,0.42] renders saturated blue vs documented dark asphalt shingles.
footprintProblem: too-small
Fix instructions: Change roof to dark neutral asphalt; verify north wing extent, keep ell extending north of fragment flagged; wrap porch/balcony and rear dormer.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/footprint-held: 49 m2 south-wing fragment only, north wing absent from trace, stays HELD; blue roof fixed to dark neutral asphalt, wrap porch/balcony and rear dormer added, balcony rail reads as floating lines.
footprintProblem: too-small
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity/footprint-held: 49 m2 south-wing fragment only, north wing absent from trace, stays HELD; blue roof fixed to dark neutral asphalt, wrap porch/balcony and rear dormer added, balcony rail reads as floating lines. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
