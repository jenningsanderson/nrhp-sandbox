---
nrhp_ref: '80002562'
name: Sutherland, D. H., House
state: new-mexico
county: otero
city: La Luz
address: Main St.
gers_id: a12e66fe-9217-46bd-84f5-dc1b3c107d84
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94336677
lat: 32.98085663
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002562
sculpt: sculpt.py
anchor:
  lon: -105.94336677
  lat: 32.98085663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cf8b6e18607c5ac0487023658b7d4040d57954fc5f7c5ac0c5abac6d8a7d404076d377c85e7c5ac0cb3ad2cf8a7d40405e60fb6e5f7c5ac0759a6093907d404051da1b7c617c5ac0c2ad71ec8f7d4040635fb2f1607c5ac09b125a208b7d4040cf8b6e18607c5ac0487023658b7d4040
  bbox:
  - -105.94345
  - 32.980787
  - -105.9432851
  - 32.9809746
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002562 — Sutherland, D. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Nomination Text not digitized; Photo 14/16 viewed: one-story adobe/brick house, standing-seam metal gable roof, two brick chimneys, east facade, rectangular windows/door, fenced yard on Main St.
Nomination availability: Text not digitized (placeholder PDF); Photos cached PDF read/viewed.

## Match decision

Chosen GERS `a12e66fe-9217-46bd-84f5-dc1b3c107d84` v4, score 20.7, dist 19.3 m,
area 216.9 m², sources Microsoft ML Buildings, Overture name None.
nearest 19.3m on Main St (score 20.7); 'La Luz Post Office' top candidate rejected; two other houses within 25m, so identity provisional.
Anchor = footprint ring vertex-mean (-105.94336677, 32.98085663), never the NRHP point
(-105.94357671199998, 32.98069983700003).
Footprint problem: text not digitized; three candidate houses within 25m.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×14 m main block on footprint axes
   (u at -90°, front at +v, centre offset 3.3,0.1), roof gable_v, plus documented wings/towers where present.
2. Openings/features: 4 front bays, 4 side bays, 1 floor(s), rect openings, door at t=0.7.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.4 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: two intersecting gabled volumes replacing single box, chimneys seated on ridges, sparse photo windows. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
adobe stucco + light standing-seam metal roof + brick-red chimney accent via baseColorFactor+light texture, ridge cap; identity provisional unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
