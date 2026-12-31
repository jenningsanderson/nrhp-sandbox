---
nrhp_ref: '86003094'
name: J. McDaniel Farm
state: delaware
county: new_castle
city: Newark
address: Paper Mill Rd. E of Pike Creek Rd.
gers_id: 23629db8-4191-4d35-95be-5190eee93c79
overture_version: 1
status: finished
lon: -75.71605205
lat: 39.7491686
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003094
anchor:
  lon: -75.71605205
  lat: 39.7491686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004c625ae5d3ed52c096a5e727e6df43404b2e104ed5ed52c05b03006ce5df43405e9c9db1d4ed52c080e552a6e2df43405fbc7a70d2ed52c0388f79d3e3df4340530ec1ccd2ed52c0eabde776e5df43401d8299a5d3ed52c06db6a805e5df43404c625ae5d3ed52c096a5e727e6df4340
  bbox:
  - -75.7161441
  - 39.7491043
  - -75.7159692
  - 39.7492113
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003094 — J. McDaniel Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1826 dated two-story five-bay gable-roofed stuccoed fieldstone house, center door with six-light fanlight, 6/6 sash, paneled/louvered shutters, two-story frame bay window over eastern two bays, shed porch across western three bays, two segmental dormers on facade, brick interior end chimneys, two-story frame lean-to on east endwall (Text Sec.7; Photo 24 dwelling from west; Photo 25 barn). Barn/garage not modelled.

MATCH: REASSIGNED: top candidate 155b804c named 'J. McDaniel farmhouse' (score 51.4, 7.2m, 408.5m2, 31.6m long) is the large tri-level barn in Photo 25, not the dwelling. Chosen candidate 1, house-sized 12.4x10m, 9.8m from NRHP point, score 30.2; identity moderate-high by size/position between barn and road. Anchor unverified.

Chosen GERS 23629db8-4191-4d35-95be-5190eee93c79 v1, score 30.2, dist 9.8 m, area 105.2 m2, Overture height None, name None, evidence ['dist 9.8m']. NRHP point [-75.71620801099994, 39.749064786000076] (never the anchor). Anchor = footprint ring vertex-mean (-75.71605205, 39.7491686), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.0 m. Eave 6.2/ridge 9.0m from two-story proportions in Photo 24; no Overture height on chosen footprint.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Stage 5 fix (fixer NF32, judge NJ29 HELD 3.4)
Largest discrepancy (near-square main block): main-block depth cut 10.0 m -> 8.2 m
(facade plane kept, rear wall/roof/band/rear windows moved, chimneys re-centred
on the new ridge), so the 9.9 m five-bay facade now reads long against a narrower
gable end. Related: accent reallocated dark green-black -> brick-brown
[0.42,0.30,0.24] so the brick end chimneys (and shutters/door) no longer read as
painted metal; gabled dormers replaced with low segmental-arched dormers;
paneled/louvered shutters added flanking facade windows; arched six-light
fanlight added over the center door. Render checked; no opening overlaps added.
`rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp verified).

## Judge reviews

# Judge review — 86003094 (separate critical judge NJ29, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Main block is near-square in plan (9.9 x 10.0 m), so the gable end reads as wide as the five-bay facade, unlike Photo 24's long facade and narrow gable end.
footprintProblem: unsure-match

Identity: moderate-high, not confirmed. The named top candidate is the tri-level barn of Photo 25 and was rightly rejected; the chosen house-sized footprint 9.8 m from the NRHP point fits the dwelling's size and position, but no name/address evidence confirms it, so the anchor stays unverified.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): two-story gable massing, east lean-to, two-story eastern bay window, western shed porch on four posts, two facade dormers and paired end chimneys all follow Section 7, and the bay rhythm is regular with no overlapping openings. Against that, the main block's proportions are too deep/square, dormers are gabled rather than segmental, shutters and the six-light fanlight are absent, and the dark green-black accent makes the brick chimneys read as painted metal. Stucco-cream walls and dark roof are the right palette. Bay/porch project beyond the footprint outline, which itself is only a reassigned match.

## Re-judge (independent re-judge NR25, did not sculpt/fix; stage-5 candidate cmp-verified byte-identical to rounds/stage-5.gltf)

Re-judge scores: 4.0/3.5/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Footprint identity remains unconfirmed (reassigned house-sized candidate, anchor unverified), and the segmental dormers are still boxy shed-capped approximations rather than true segmental-arched dormers.
footprintProblem: unsure-match

Identity: moderate-high, not confirmed — named top candidate is the Photo 25 tri-level barn and was rightly rejected; chosen footprint fits dwelling size/position 9.8 m from NRHP point, but no name/address evidence confirms it.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 depth cut to 8.2 m against the 9.9 m five-bay facade fixes the prior near-square plan; two-story gable massing with east lean-to, two-story eastern bay window and western shed porch on four posts reads as Photo 24/Section 7. Openings are regular with no visible overlaps; added facade shutters and arched fanlight over the center door close prior gaps (upper windows behind the bay are hidden, bay carries its own). Features improved: low dormers with arched lights, paired end chimneys, porch/bay/lean-to all present, though dormer caps remain shed-like. Materials scored from sculpt.py palette, not the beige flat render: cream stucco texture [0.9,0.86,0.76], dark roof, brick-brown accent [0.42,0.30,0.24] now correctly carries brick chimneys/shutters/door. Footprint fit held at 3.0 for the unconfirmed reassigned match despite the improved proportions; no regression vs prior JUDGE.md.
