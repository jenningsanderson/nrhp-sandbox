---
nrhp_ref: '79003716'
name: Chicago, Milwaukee, St. Paul, and Pacific Depot
state: minnesota
county: murray
city: Fulda
address: St. Paul and Front Sts.
gers_id: 17ba7f64-0583-4e93-8dcf-75fea147618e
overture_version: 4
status: finished
held_reason: null
lon: -95.60100875
lat: 43.86956337
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003716
sculpt: sculpt.py
anchor:
  lon: -95.60100875
  lat: 43.86956337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b6662b2f79e657c0cda156e24bef45404e976a0b74e657c0bb3665b84bef4540955dd5fe73e657c06155bdfc4eef454087d1bd9877e657c0ba86191a4fef4540b1506b9a77e657c0e47b90af4eef45405d4cd82379e657c09cb525bc4eef4540b6662b2f79e657c0cda156e24bef4540
  bbox:
  - -95.6011465
  - 43.8694983
  - -95.6008298
  - 43.8696015
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 79003716 — Chicago, Milwaukee, St. Paul, and Pacific Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Fulda depot: frame, essentially rectangular; two-story section (waiting room, ticket office, agent's quarters) plus one-story baggage/freight room, both gable-roofed with simple eaves; wide paneled doors on both longitudinal facades (street door with glass transom); dado band around baggage room and between stories, diagonal-siding panels below/between windows, Stick/Eastlake motifs. Section 7 read; Photos PDF viewed.

## Match decision

Chosen GERS `17ba7f64-0583-4e93-8dcf-75fea147618e` v4, score 35.5, dist 4.5 m,
area 268.8 m², sources Microsoft ML Buildings, margin 17.7 over next candidate.
Score 35.5, dist 4.5 m, area 268.8 m2, margin 17.7; elongated 25.5x11.8 m footprint fits depot plan; nearer than two larger neighbours to the south, rejected on distance/plan.
Anchor = footprint ring vertex-mean (-95.60100875, 43.86956337), never the NRHP point
(-95.60080832499995, 43.869461767000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.5×11.4 m frame (u at 180°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 6.4 m / total 8.6 m. Two-story eave 6.4 m / ridge 8.6 m; baggage eave 3.6 m, from photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 79003716 Chicago, Milwaukee, St. Paul, and Pacific Depot, Fulda

Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Stick/Eastlake detail and diagonal-siding panels are reduced to token dado bands, and the cream wall colour is paler than the weathered frame in the photo
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Two-story section plus one-story baggage/freight room, both gable-roofed, wide doors on both longitudinal facades, dado bands and two chimneys match Section 7/photo; elongated footprint fits the depot plan with a clear margin. Bay rhythm is regular; end elevations are sparse. Regression/detail: stage-3 = candidate; no irregular window shapes, signage absent (none documented as modelled), chimneys plausible.
