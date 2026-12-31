---
nrhp_ref: '83001368'
name: N. C. Downs House
state: delaware
county: kent
city: Kenton
address: SR 1412
gers_id: e4ce10c4-fb91-4e64-8b79-1a1624bcb181
overture_version: 1
status: finished
lon: -75.69968834
lat: 39.23522488
eave_height_m: 6.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001368
anchor:
  lon: -75.69968834
  lat: 39.23522488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003509de90c6ec52c0bc2429441b9e4340d645c0d7c6ec52c056c9117c1d9e4340fe00b562c9ec52c0742a74b91c9e43405ec4d21bc9ec52c046c6b4801a9e43403509de90c6ec52c0bc2429441b9e4340
  bbox:
  - -75.6997916
  - 39.2351838
  - -75.6996195
  - 39.2352748
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001368 — N. C. Downs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1636: c.1820 '3-bay, 2-story brick', Flemish facade common-bond other walls, corbelled brick cornice, interior gable-end chimneys, four added dormers two each roof face, central pent roof evidence facade, first floor 6/9 second 6/6, recessed door transom; 1-1/2-story frame kitchen wing west gable end 3-bay central door interior chimney brick foundation weatherboard under asbestos, small 1-story wing attached, short rear wing central. Photo SE: whitewashed brick main, two facade dormers, frame wing left, gable attic windows.

MATCH: TOP candidate chosen: named 'N. C. Downs House' OSM score48.3 dist91.5m area104.4m2, 13.6x7.6m rectangle east toward Road 1412; unnamed 48f9bbf9 108.0m2 west is likely duplicate/neighbour outline. Rectangle merges main+west wing; rear wing not in outline. Identity high (name), split inferred.
Chosen GERS e4ce10c4-fb91-4e64-8b79-1a1624bcb181 v1, score 48.3, dist 91.5 m, area 104.4 m2, Overture height None, sources ['OpenStreetMap'], name N. C. Downs House, evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.73 'N. C. Downs House'"]. NRHP point [-75.70059412126857, 39.23466116087192] (never the anchor).
Anchor = footprint ring vertex-mean (-75.69968834, 39.23522488), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.0 m, total 9.7 m. Main eave 6.0/ridge 9.0m, wing eave 4.2/ridge 6.4m, chimneys 9.7m from Photo; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: rectangle merges main and west wing; rear short wing outside outline omitted.

## Stage 5 fix (KF12)
Removed invented full-width pent/awning roof (nomination records only evidence of a lost central pent; photo shows none). Related materials: main block whitewashed brick (paler wall colour, brick texture retained), frame kitchen wing now pale weatherboard (trim) incl. gable instead of brick, tight dark brick foundation plinths replacing oversized pale slab. Regression: 3-bay rhythm, dormers, chimneys, silhouette otherwise unchanged. Rendered candidate (both azimuths) and viewed; candidate == rounds/stage-5.gltf.

## Judge reviews

# Judge — 83001368 N. C. Downs House (separate critical judge KJ11, did not sculpt)
Final scores: 3.5/3.5/3.0/2.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: A full-width pent/awning roof is built across the facade although the nomination records only evidence of a lost central pent roof, inventing a silhouette feature the photo does not show.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Evidence: README+sculpt.py, cache-K8 nomination Text K-1636 + Photo, fresh render of candidate.gltf via pipeline/render_gltf_png.py.
Justification: Massing/roof 3.5 — two-story three-bay brick main block with gable roof, interior end chimneys, four dormers (two per face) and lower west frame kitchen wing match Sec.7/photo, but the wing is bulky and the short central rear wing and small one-story wing are omitted. Openings/bays 3.5 — regular three-bay facade with central door, tall first-floor and shorter second-floor windows, wing central door flanked by windows, and gable-end windows are correct in rhythm; transom/recess and 6/9 vs 6/6 sash are not legible. Features 3.0 — dormers, corbelled-cornice band and three chimneys present; corbelling, Flemish vs common bond and the invented pent roof (above) weaken it. Materials/color 2.5 — brick texture is used for the whole building including the frame wing, and the pinkish-brown wall colour misses the whitewashed brick of the photo. Footprint fit 3.0 — 13.6x7.6 m rectangle merges main block and west wing with the split inferred and the rear wing outside the outline omitted. Regularity/regression: openings regular; pent roof is added complexity without surviving evidence.
Identity: confident by exact name 'N. C. Downs House' on the chosen OSM footprint east toward Road 1412, with form/dormers/wing matching the photo; a similar unnamed outline to the west is a likely duplicate/neighbour, and the anchor is unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Model dormers are gabled whereas the southeast photo shows low shed dormers, and the short central rear wing and small 1-story wing are omitted.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf; rendered both obliques and compared with cache-K8 text/photo. Stage-5 fix addressed the prior largest discrepancy: the invented full-width pent/awning roof is removed (nomination records only evidence of a lost central pent; photo shows none), the main block is now whitewashed brick with brick texture retained, the frame kitchen wing is pale weatherboard including its gable instead of brick, and tight dark brick foundation plinths replace the oversized pale slab. Massing 3.5 — 2-story 3-bay main block, interior end chimneys, four dormers (two per face) and lower west frame wing match, rear/small wings omitted. Openings 3.5 — regular 3-bay facade, central door, wing central door flanked by windows, gable windows. Features 3.5 — dormers, cornice band and three chimneys present; dormer roof form differs from photo as noted. Materials 3.5 — whitewash/pale weatherboard distinction now reads. Footprint 3.0 — named rectangle merges main and west wing with inferred split and rear wing outside the outline. No regression: rhythm and silhouette otherwise unchanged, removed feature was the unevidenced one. Passes exactly at the bar.
Identity confidence: high (exact-name footprint; anchor unverified, duplicate/neighbour outline to the west noted).
