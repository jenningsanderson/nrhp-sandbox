---
nrhp_ref: '80003950'
name: Jolley, Francis Marion, House
state: utah
county: sanpete
city: Manti
address: Off U.S. 89
gers_id: 29bf683e-23ce-44ce-ad03-9fa9abf1e678
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.633010875
lat: 39.262281725
eave_height_m: 4.7
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003950
anchor:
  lon: -111.633010875
  lat: 39.262281725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008850002082e85bc02d0208c490a14340a697bd1182e85bc0d220600894a143402711e15f84e85bc0aed4b32094a14340d4298f6e84e85bc09e7532dd90a143408850002082e85bc02d0208c490a14340
  bbox:
  - -111.633083
  - 39.2622304
  - -111.6329388
  - 39.262333
publishable: false
footprint_problem: too-big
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

# 80003950 — Jolley, Francis Marion, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story brick double-pen house 34 ft wide 18 ft deep, symmetrical facade window-door-window-window, four brick wall dormers over lower openings, cement lintels/sills, small adobe rear east T room, ridge chimney + north fireplace. Photos p.1 viewed (four dormer gables front).

## Match decision

Assumptive identity held: nearest 15.6 m, score 24.4, 134 m2 vs documented ~57 m2+T (trace oversize/merged); house modelled at documented scale inset. Next candidates 32 m+ rejected.
Anchor = footprint ring vertex-mean (-111.633010875, 39.262281725),
never the NRHP point [-111.63292732899998, 39.26247041200003]. Footprint 133.7 m2,
dist 15.6 m, score 24.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.7 m, total 7.9 m. Eave 4.7 m, ridge 7.9 m, wall dormers full scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: brick desaturated, cement lintels, dormer windows over each lower opening (window-door-window-window rhythm verified in code), adobe rear T distinguished, smaller chimneys; documented scale inset, identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003950 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity held: assumptive 15.6 m, 134 m2 trace vs documented 34x18 ft (~57 m2)+T, oversize/merged; cache does not prove identity. Four wall dormers are excellent; brick over-saturated, facade rhythm window-door-window-window needs checking.
footprintProblem: too-big
Fix instructions: Verify identity, keep documented scale inset; desaturate brick, cement lintels, adobe rear T distinction.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 15.6 m, 134 m2 trace vs documented 34x18 ft+T) stays HELD; four wall dormers, correct window-door-window-window rhythm, desaturated brick and cream adobe rear T read well.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 15.6 m, 134 m2 trace vs documented 34x18 ft+T) stays HELD; four wall dormers, correct window-door-window-window rhythm, desaturated brick and cream adobe rear T read well. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
