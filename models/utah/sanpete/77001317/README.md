---
nrhp_ref: '77001317'
name: Rasmussen, Morten, House
state: utah
county: sanpete
city: Mount Pleasant
address: 417 W. Main St.
gers_id: da65b8fc-ed59-4802-8e78-654aa073e451
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.46330138333333
lat: 39.54642818333333
eave_height_m: 6.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001317
anchor:
  lon: -111.46330138333333
  lat: 39.54642818333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f948efc0a5dd5bc0f05586ccf0c5434011018750a5dd5bc06dd38ed1f0c543407c58b961a5dd5bc0831d5abff4c543400f0fbcb5a7dd5bc0a76906a7f4c54340aad381aca7dd5bc09cad179ef2c54340e692aaeda6dd5bc06c297ba6f2c54340161747e5a6dd5bc0029365d2f0c543403fc16ad1a7dd5bc0089854c8f0c54340ecc20fcea7dd5bc00eb7e809f0c543408d7857e2a6dd5bc073f22213f0c54340a5ba25dea6dd5bc06eabb420efc5434087eccdb9a5dd5bc09225732cefc54340f948efc0a5dd5bc0f05586ccf0c54340
  bbox:
  - -111.4633678
  - 39.5463601
  - -111.463215
  - 39.5465316
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 77001317 — Rasmussen, Morten, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story T-plan red brick Federal house 1875, symmetrical front each level central door flanked by two windows, 6/6 sash Federal lintel caps, square-post bracketed front porch, roofed porch along T trunk east, one-story kitchen west, boxed moulded cornice paired brackets, steep 12/12 roof, southern gable chimney remains. Photos p.1 viewed (front + porch, ivy).

## Match decision

REASSIGNED identity held: nearest west candidate 261 m2 plain rectangle rejected as neighbour/merged; chosen east candidate 182 m2, 13.1 m, whose stepped T-shaped outline converges with documented T plan. Score 26.9 vs 28.2, shape convergence governs.
Anchor = footprint ring vertex-mean (-111.46330138333333, 39.54642818333333),
never the NRHP point [-111.46347830299999, 39.546478802000024]. Footprint 181.7 m2,
dist 13.1 m, score 26.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.5 m, total 9.6 m. Eave 6.5 m two-story high ceilings, ridge 9.6 m 12/12 pitch.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: brick desaturated, Federal lintel caps both levels, paired-bracket cornice, T-trunk east porch rail, west kitchen windows/band, smaller gable chimney; reassignment identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 77001317 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity held: reassigned to east T-shaped candidate (13.1 m) over nearer rectangle; shape convergence is not proof. T-plan, symmetrical doors/windows and porches are good; brick is over-saturated.
footprintProblem: unsure-match
Fix instructions: Verify reassignment; desaturate brick, add Federal lintel caps, paired-bracket cornice, T-trunk east porch and west kitchen.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity-held (reassigned east T candidate) not proven, stays HELD; T-plan, symmetrical bays, balcony/porches, lintel caps and bracket cornice good, brick desaturated but still red.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (reassigned east T candidate) not proven, stays HELD; T-plan, symmetrical bays, balcony/porches, lintel caps and bracket cornice good, brick desaturated but still red. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
