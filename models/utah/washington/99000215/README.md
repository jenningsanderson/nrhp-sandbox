---
nrhp_ref: 99000215
name: Leavitt, Lemuel and Mary Ann, House
state: utah
county: washington
city: Santa Clara
address: 1408 Quail
gers_id: 29be6a10-0a5a-4079-a8f8-ff86a249dcb0
overture_version: 3
status: finished
lon: -113.65586165
lat: 37.1321894
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000215
anchor:
  lon: -113.65586165
  lat: 37.1321894
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000500000098d41a94fa695cc09a84c1ebe99042403343f4b5f8695cc01d07b9e6e990424016e52db2f8695cc0215c5c3eed9042407a765490fa695cc09ed96443ed90424098d41a94fa695cc09a84c1ebe9904240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 99000215 — Leavitt, Lemuel and Mary Ann, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

c.1900 one-story brick Victorian Eclectic hall/parlor, sandstone foundation, wood shake roof, front west four bays two inner entries, brick relieving arches, larger left window, 2/2 sash, Bungalow porch battered columns concrete plinths/wall, rear ell flush north gable central chimney, flat-roof section south rear, salmon brick common bond, central chimney front. Photo p.1 viewed (porch, brick).

## Match decision

Reassigned by exact name: 29be6a10 'Lemuel & Mary Ann Leavitt House' 114 m2, 58 m south; point-in 2dc38a4d (269 m2 merged/modern) rejected. Accepted.
Anchor = footprint ring vertex-mean (-113.65586165, 37.13218940),
never the NRHP point [-113.65591840199994, 37.132768200000044]. Footprint 114.1 m2,
dist 58.3 m, score 16.9, name Lemuel & Mary Ann Leavitt House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 6.8 m (documented stories/photo
proportions; Overture height 5.49491024017334).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Chimneys oversized; Bungalow porch columns thin vs documented battered columns on concrete plinths.
footprintProblem: none
Regression check: Four-bay front rhythm and salmon-brick palette correct; porch open not solid; rear ell/flat section present in massing.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar; exact-name reassignment accepted over merged point-in trace.
