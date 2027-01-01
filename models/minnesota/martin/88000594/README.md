---
nrhp_ref: '88000594'
name: First Church of Christ Scientist
state: minnesota
county: martin
city: Fairmont
address: 222 Blue Earth Ave., E.
gers_id: 08b25944-0fc3-4363-92d5-edd0bd2ec9dd
overture_version: 2
status: finished
held_reason: null
lon: -94.45967725
lat: 43.65195122
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000594
sculpt: sculpt.py
anchor:
  lon: -94.45967725
  lat: 43.65195122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008dcd339b6c9d57c02039e34570d34540ffd604076a9d57c055f0805770d34540ffed0d196a9d57c0645d370076d345408de43cad6c9d57c0c46570ef75d345408dcd339b6c9d57c02039e34570d34540
  bbox:
  - -94.4597581
  - 43.6518638
  - -94.4595964
  - 43.6520386
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000594 — First Church of Christ Scientist

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1898 First Church of Christ Scientist: Richardsonian Romanesque, 45x65 ft, massive rock-faced red Sioux quartzite with buff limestone polychromy, steep hipped roof with short intersecting gables on north/west/east, three small round-arched stained-glass windows in each gable, main north entrance recessed behind pointed arch with buff voussoirs and round-arched transom, paired tall round-arched stained-glass windows flanking and on side/rear walls, square corner piers projecting above corners, heavy eave corbels, contrasting water table/foundation/belt courses, tall brick chimney on west wall. Section 7 read; Photos PDF viewed.

## Match decision

Chosen GERS `08b25944-0fc3-4363-92d5-edd0bd2ec9dd` v2, score 38.6, dist 1.4 m,
area 243.7 m², sources OpenStreetMap, Microsoft ML Buildings, margin 16.4 over next candidate.
Score 38.6, dist 1.4 m, area 243.7 m2 vs documented 45x65 ft (272 m2); footprint 12.7x19.1 m converges with documented plan, margin 16.4.
Anchor = footprint ring vertex-mean (-94.45967725, 43.65195122), never the NRHP point
(-94.45962499299998, 43.65185302100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×19.4 m frame (u at 0°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 6.6 m / total 10.6 m. Eave 6.6 m / steep hip total 10.6 m, chimney to 12.4 m, from photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 88000594 First Church of Christ Scientist

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: short intersecting gables are reduced to small dormers and the square corner piers protrude as plain buff sticks, losing the rock-faced quartzite polychromy
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Steep hipped roof, paired tall round-arched stained-glass windows, pointed-arch main entrance, triple gable windows, corbelled eave band, belt/water-table courses and tall west chimney match Section 7/photo; footprint converges with documented 45x65 ft. Regression/detail: stage-3 = candidate; arched windows regular and paired, chimney silhouette correct, no signage/spire confusion.
