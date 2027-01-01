---
nrhp_ref: '78002688'
name: Larsen-Noyes House
state: utah
county: sanpete
city: Ephraim
address: 96 E. Center St.
gers_id: 4299d0bc-8106-42a8-97cc-1408b59a925c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.584605425
lat: 39.359499425
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002688
anchor:
  lon: -111.584605425
  lat: 39.359499425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065a2adef68e55bc05c1e6b4606ae4340b1a94e626be55bc08098295206ae4340b7c5466a6be55bc023d0aae001ae4340a15e3af768e55bc09415c3d501ae434065a2adef68e55bc05c1e6b4606ae4340
  bbox:
  - -111.5846811
  - 39.359431
  - -111.5845298
  - 39.3595679
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 78002688 — Larsen-Noyes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story Victorian pattern-book house, brick on rusticated stone foundation, irregular plan four gabled wings + octagonal tower NE corner with segmental bell roof + finial, shed-roof porches (three), hip dormers, dentiled friezes, tall decorative chimneys, art-glass transoms. Photos p.1 viewed (tower + porch front).

## Match decision

REASSIGNED identity held: top candidate Graham Science Center 2185 m2 at 70.1 m rejected by name/size; chosen nearest plausible 193 m2 at 19.6 m, score 20.4, over southern 157 m2 at 20.9 m by address-side convergence (96 E Center, centroid latitude matches point).
Anchor = footprint ring vertex-mean (-111.584605425, 39.359499425),
never the NRHP point [-111.58435341199998, 39.35950179400004]. Footprint 192.8 m2,
dist 19.6 m, score 20.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.8 m. Eave 6.4 m, gable ridge 9.2 m, tower bell top 9.8 m + finial from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: brick desaturated, octagonal tower given segmental bell roof + frieze band + finial (not plain cone), SW gabled wing separated, third porch, extra dormer, dentiled friezes, smaller banded decorative chimneys; identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 78002688 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held: reassigned 19.6 m candidate after rejecting named science center; cache does not prove identity. Octagonal NE tower reads as plain cone, four gabled wings/three porches/hip dormers are compressed, brick over-saturated.
footprintProblem: unsure-match
Fix instructions: Verify identity; give tower segmental bell roof + finial, separate four wings and porches, dentiled friezes, decorative chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (reassigned 19.6 m candidate) not proven, stays HELD; octagonal tower now has segmental bell roof/finial, four wings/porches and dentiled friezes separated, brick still saturated.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (reassigned 19.6 m candidate) not proven, stays HELD; octagonal tower now has segmental bell roof/finial, four wings/porches and dentiled friezes separated, brick still saturated. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
