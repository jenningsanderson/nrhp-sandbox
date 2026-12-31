---
nrhp_ref: '73000536'
name: Williams House
state: delaware
county: new_castle
city: Odessa
address: 1.2 mi. NW of Odessa on Marl Pit Rd.
gers_id: 4c66eb6d-985b-434b-b42c-e9f97a9b497a
overture_version: 1
status: finished
lon: -75.68018236666666
lat: 39.46676958888889
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000536
anchor:
  lon: -75.68018236666666
  lat: 39.46676958888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000025ba1dd088eb52c0440e5bc4c1bb4340604260408aeb52c0f3b116fabbbb43402c4f7ba587eb52c01e37fc6ebabb434008aa46af86eb52c0bc08ae4dbebb43407315e69887eb52c0aa8317d8bebb4340d3ef0c6487eb52c0c2d952acbfbb4340085ff30588eb52c09ee9ca0cc0bb4340c64153c087eb52c0a35e4b23c1bb434025ba1dd088eb52c0440e5bc4c1bb4340
  bbox:
  - -75.6803132
  - 39.466627
  - -75.6800955
  - 39.4668508
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000536 — Williams House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'Woodlawn, built in 1859 by Jonathan Knight Williams'; 'five bays wide, two stories tall with an attic under the gabled roof, and L-shaped in plan. It is constructed entirely of brick, in common bond'; 'windows throughout the house are double-hung, six-over-six sash with stone lintels and sills'; 'paneled shutters painted white on the windows of the first floor and louvered shutters painted green on the windows of the second'; 'plain cornice with large modillions runs entirely around the house'; 'Most of the original viewing platform remains on the ridge of the gable'; 'full-width single-story porch on the facade has been replaced with a small Greek Revival stoop'; 'Much of the original tin roof with raised seams remains'; wing 'originally contained a side stair, dining room, and kitchen'. Photos viewed: five-bay brick front, three pedimented dormers, central stoop with columns, end chimneys, ridge platform; rear view with lower wing, dormer, and porch in the inside corner of the L.

## Match decision

Top candidate chosen: exact-ish name 'J.K. Williams House', point-in-footprint, score 111.9. Identity confident. Footprint L plan decomposed into main block plus rear wing and connector; front taken as +v (NNE) face.

Chosen GERS 4c66eb6d-985b-434b-b42c-e9f97a9b497a v1, score 111.9, dist 0.0 m,
area 258.6 m2, Overture height None, name 'J.K. Williams House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.88 'J.K. Williams House'"]. NRHP point [-75.68021714099996, 39.46677647100006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.68018236666666, 39.46676958888889), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u-7.9..6.7 v-0.1..13.9, eave 7.4 ridge 10.8 gable axis u, three front dormers, five bays, Greek Revival stoop, ridge viewing platform, end chimneys; rear wing u0.7..6.7 v-7.1..-0.1 plus connector u-2.8..0.7 v-3.1..-0.1, lower gable, porch in L corner.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 7.4 m, total 10.8 m. Eave 7.4 m, ridge 10.8 m (two stories + attic) from photos; no Overture height.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

5. Stage-5 fix (judge HELD 3.40; largest discrepancy: main block near-square
   14.6 x 14.0 m, compressing the L wing): main block depth cut to 10.0 m
   (v 3.9..13.9); rear footprint strip reallocated to a lower rear ell and a
   longer connector, and the L wing now runs the full depth back from the
   main rear wall. Brick darkened toward the photos, front shutters added
   (paneled/louvered both trim in the 4-material palette), ridge viewing
   platform rebuilt as a narrow deck on the ridge with railing posts instead
   of a bar on the slope, end chimneys reseated on the new ridge line.
   Five-bay front, dormers and stoop unchanged. Render checked vs photos:
   side silhouette, wing, platform and shutters read. `rounds/stage-5.gltf`
   = candidate (byte-identical).

## Judge reviews

# Judge review — 73000536 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000536-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.0/4.0/3.5/3.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Main block is modelled near-square (14.6x14.0 m), too deep for the five-bay Georgian house, compressing the L-plan wing.
footprintProblem: none

## Justification
Massing/roof 3.0: five-bay main block, lower rear wing, connector and L-corner porch are present, but main-block depth equals its width, distorting side silhouette versus photos; ridge viewing platform reads as a bar on the roof slope in the render. Openings/bays 4.0: regular five-bay front, central door, two-bay sides and wing openings match text/photos. Features 3.5: three pedimented front dormers, modillion cornice band, Greek Revival stoop, ridge platform and end chimneys present; white paneled / green louvered shutters not modelled. Materials/color 3.0: brick rendered pale tan versus dark brick in photos; grey tin roof plausible. Footprint fit 3.5: exact-ish name point-in-footprint, L outline filled, but depth allocation between main block and wing is inferred and likely wrong.

Identity confidence: high — Overture name 'J.K. Williams House', point-in-footprint, score 111.9.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/4.0/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Brick still renders pale tan versus dark brick in photos and green louvered second-floor shutters are not distinguished from white paneled first-floor shutters.
footprintProblem: none
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); rendered to judge-scratch-NR5/73000536.png vs cache-NC8 photos. Stage-5 fix addressed prior largest discrepancy: main block depth cut 14.0 to 10.0 m, rear strip reallocated to lower ell/connector, L wing runs full depth back, side silhouette and wing now read; ridge viewing platform rebuilt as narrow deck with railing posts on the ridge, front shutters added, end chimneys reseated, brick darkened in code. Five-bay front, three pedimented dormers, modillion cornice and Greek Revival stoop retained, regular bay rhythm, no regression. Footprint L outline filled, depth allocation now plausible. Identity: high, Overture name 'J.K. Williams House', point-in-footprint, score 111.9.
