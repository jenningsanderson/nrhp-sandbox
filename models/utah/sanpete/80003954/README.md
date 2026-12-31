---
nrhp_ref: '80003954'
name: Staker, James B., House
state: utah
county: sanpete
city: Mount Pleasant
address: U.S. 89
gers_id: 5b482a8f-0186-4da1-a001-0b0616606b22
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.45577165000002
lat: 39.54991738333333
eave_height_m: 5.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003954
anchor:
  lon: -111.45577165000002
  lat: 39.54991738333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003e42cd902add5bc0c8ae59d361c643403826d5882add5bc0f127cf6163c6434085f12e722add5bc05c68f86063c64340971705662add5bc0b47977bf65c6434096815e132ddd5bc061a92ee065c6434054d7eb272ddd5bc04b5f63f261c643403e42cd902add5bc0c8ae59d361c64340
  bbox:
  - -111.4558811
  - 39.5498604
  - -111.4557128
  - 39.549984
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

# 80003954 — Staker, James B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Brick 1.5-story central-passage house, symmetrical five-bay east facade second-level central door, 1.5-story brick rear T, gable-end stove chimneys, large two-tier pedimented portico east on Tuscan columns spindled balcony, similar rear portico, Italianate paired brackets, pedimented window heads. Photos p.1 viewed (portico front).

## Match decision

Assumptive identity held: nearest 6.3 m, score 33.7 just under threshold, 184 m2, huge margin over 51 m+ candidates; convergence by size/address.
Anchor = footprint ring vertex-mean (-111.45577165000002, 39.54991738333333),
never the NRHP point [-111.45593561499999, 39.549932643000034]. Footprint 183.6 m2,
dist 6.3 m, score 33.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.0 m, total 8.4 m. Eave 5.0 m, steep ridge 8.4 m, two-tier portico full scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: brick desaturated, two-tier pedimented portico rebuilt front (Tuscan columns both tiers, capitals, entablature, spindled balcony, pediment) and rear, Italianate paired brackets, pedimented heads, smaller chimneys; identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003954 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held: score 33.7 just under threshold at 6.3 m, huge margin but cache does not prove identity. Two-tier pedimented portico on Tuscan columns/spindled balcony and five-bay east facade with second-level central door do not read clearly; brick over-saturated.
footprintProblem: unsure-match
Fix instructions: Verify identity; rebuild two-tier portico pediment/columns/balcony front and rear, Italianate paired brackets, pedimented heads.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity-held (score 33.7 under threshold at 6.3 m) not proven, stays HELD; two-tier pedimented portico/balcony front and rear, five-bay facade and paired brackets now read, brick still red and rear portico reads detached in az215.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (score 33.7 under threshold at 6.3 m) not proven, stays HELD; two-tier pedimented portico/balcony front and rear, five-bay facade and paired brackets now read, brick still red and rear portico reads detached in az215. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
