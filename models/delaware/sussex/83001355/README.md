---
nrhp_ref: '83001355'
name: Dr. Dawson House
state: delaware
county: sussex
city: Milford
address: 200 SE Front St.
gers_id: 168e32e7-53d2-437b-9b65-d05978cf0992
overture_version: 2
status: held
lon: -75.42577502500001
lat: 38.9121905
eave_height_m: 6.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001355
anchor:
  lon: -75.42577502500001
  lat: 38.9121905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002272fa7a3edb52c037b68df5c37443400eb67d3441db52c0e341695ec47443401a05775641db52c097827f5bc1744340d4a6a0913edb52c0ebf6a3f2c07443402272fa7a3edb52c037b68df5c3744340
  bbox:
  - -75.4258629
  - 38.9121383
  - -75.4256885
  - 38.9122427
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: 3f2dda6c-67e9-472d-b7b3-71880cc23fa8
  fix_agent: a6101623-d42a-4164-a1d9-e0c98335a3d1
  rejudge_agent: 15662a14-0e33-4f7f-a157-e9aa592fdb4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001355 — Dr. Dawson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Double 2-story frame Gothic Revival: two mid-19th-c. houses joined, 5-bay center-hall plan on brick foundation, openings/roof at two levels (right/east raised), steep gables + cross gables both sides with lancet windows, 1-story projecting bay west face 4/4 sash + side entrance, porch over middle 3 bays (rounded/chamfered posts, turned balusters, awning), chimney stacks both right-side interior gable ends, 2-story wing (read as east half). Photo p.1 viewed (porch front, west bay right in view, raised east half).

Match decision: REASSIGNED from top e284cbbe (37.7, 2.3m, 121.8m2) to 2nd 168e32e7 (36.4, 3.6m, 148.3m2): Dawson is SE corner of S.E. Front St/Montgomery Ave on 52x60ft lot, so house must front Front St; chosen footprint north edge is ~13m south of Carlisle (205, north side) across the street, top candidate sits a full house-depth (~16m) further south = rear neighbour. Margin only 1.3, setback/corner evidence decisive. Anchor unverified.

Identity confidence: moderate-high after reassignment — corner-lot/frontage evidence; NRHP point falls in gap between the two houses, no Overture name. Chosen GERS 168e32e7-53d2-437b-9b65-d05978cf0992 v2,
score 36.4, dist 3.6 m, area 148.3 m2,
Overture height 3.286700487136841, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['dist 3.6m']. NRHP point [-75.42581725899998, 38.91211514200006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.42577502500001, 38.9121905), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.5 m, total 11.0 m. West eave 5.7/ridge 8.7, east raised eave 6.5/ridge 9.7, chimneys 11.0 from photo/text two levels; Overture height 3.29 not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage-5 fix (2026-12-30)
Judge largest discrepancy addressed (identity remains unproven/moderate, unchanged): full-depth intersecting cross-gable roofs replaced by front/rear cross-gable projections into the main slopes only, ridges below main ridges, cleaning the roof cluster; front corrected to true 5-bay centre-hall rhythm (2 windows each side + centre door/window above, was 6+door), rear given regular 5-bay two-floor rhythm and side elevations two bays both floors (was near-blank). Two-level west/east heights, porch, projecting bay and paired chimneys retained. Render viewed: cross gables read as clean projections with lancets, regular openings, no added complexity without evidence. `rounds/stage-5.gltf` = candidate.

## Judge reviews

Final scores: 3.0/3.0/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Intersecting main/cross gables form a messy roof cluster and the reassigned footprint identity remains unproven (NRHP point in gap, 1.3-point margin).
footprintProblem: unsure-match

Identity: moderate only — reassignment to SE-corner/frontage footprint is reasoned, but no name/point-in-footprint confirmation. Justification: two-level joined houses, steep/cross gables with lancets, west projecting bay, middle porch and paired chimneys are attempted and pale frame/dark roof fits; render rear/side is near-blank, front has six windows plus center door against stated 5-bay rhythm, and roof intersections regress into overlapping planes. Held pending identity verification and roof/opening cleanup.

Judge: separate critical judge J6, did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render with cached nomination text/photos.

## Re-judge stage-5 (R6, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Reassigned footprint identity remains unproven (NRHP point in gap between houses, 1.3-point match margin, no name/point-in-footprint confirmation).
footprintProblem: unsure-match
Justification: Stage-5 fix verified in render (candidate=stage-5) vs nomination photo: cross gables now clean front/rear projections with lancets below main ridges (messy intersecting cluster gone, no regression), front corrected to 5-bay centre-hall, rear/side elevations given regular two-floor rhythm; two-level joined houses, porch, west projecting bay, paired chimneys and pale frame/dark roof retained. Massing/openings/features/materials all improve to 3.5, but footprint fit stays 2.5 on identity alone, so pass gate (mean>=3.5, none<3, footprint>=3) fails. Identity: moderate only, unchanged by fix.
