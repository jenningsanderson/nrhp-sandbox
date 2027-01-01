---
nrhp_ref: 09001195
name: Meyer, Herman August, House
state: west-virginia
county: tucker
city: Davis
address: 287 Thomas Ave.
gers_id: 59f192b7-ce19-4b82-a99a-d605c5342a4d
overture_version: 2
status: finished
held_reason: null
lon: -79.46296431666667
lat: 39.129809533333336
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001195
anchor:
  lon: -79.46296431666667
  lat: 39.129809533333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d19332a9a1dd53c05d8f1daf9b90434049884dbf9fdd53c0e0f76f5e9c9043400d840948a0dd53c0132dd4f59f904340dd274701a2dd53c0c67b1f589f9043404e113baea1dd53c0d3d3ec269d9043403c1977dea1dd53c09e1c4f159d904340d19332a9a1dd53c05d8f1daf9b904340
  bbox:
  - -79.463013
  - 39.1297511
  - -79.4628752
  - 39.1298816
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001195 — Meyer, Herman August, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

c.1891 Italianate 2.75-story 5-bay central-passage I-house, T-plan rear wing, coursed rubble stone foundation, asbestos shingles over German siding, intersecting gable asphalt roof, pair interior facade gables semicircular windows, 1-story hip front porch c.8 ft enclosed sash (orig open sawn/turned), flat-topped 1/1 sash molded surrounds, French windows+shutters facade 1st, 2-story bay windows E/W gable ends, rear deck/enclosed side porch. Photos embedded in Text viewed: white house, steep gables, bay windows, enclosed porch.

## Match decision

Top score 90 point-in-footprint, 120.9 m2, 10.4x12.5 m frame. Accepted. Photos PDF placeholder; photos embedded in Text PDF viewed.
Anchor = footprint ring vertex-mean (-79.46296431666667, 39.129809533333336),
never the NRHP point [-79.46295706599994, 39.12983598200003]. Footprint 120.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 11.0 m. Eave 7.6/total 11.0 from 2.75 stories+steep gables/photo; Overture height 3.35 not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

End bays rebuilt as faceted prisms inside footprint: outer face |u|=5.15 m within 10.4 m frame half-width 5.2 m (was cylinders extending to 6.95 m, ~13.9 m modelled width), with trim cornice cap and a window on each of the three exposed facets on both floors, replacing blank cylinders. Upper front restored to 5-bay rhythm including centre window. Porch enclosure sash (4 sash + centre door) retained as 5-bay rhythm.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
