---
nrhp_ref: '83001383'
name: Wright-Carry House
state: delaware
county: kent
city: Kenton
address: Commerce St.
gers_id: 2fba306f-b136-47fe-aa9f-e9e819e4e490
overture_version: 2
status: held
lon: -75.66527844444445
lat: 39.226536611111115
eave_height_m: 6.1
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001383
anchor:
  lon: -75.66527844444445
  lat: 39.226536611111115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000badbf5d294ea52c02fc61bf4009d43409087bebb95ea52c0f499fdcbff9c43403dee5bad93ea52c09789c7eafb9c434044b1cba692ea52c0fb62a538fd9c4340af64220093ea52c06c8e18e2fd9c4340eb68667792ea52c0c577bd8ffe9c4340ea060abc93ea52c02fc61bf4009d43409cf3f86294ea52c01870e01f009d4340badbf5d294ea52c02fc61bf4009d4340
  bbox:
  - -75.665389
  - 39.2264379
  - -75.6651896
  - 39.2265916
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001383 — Wright-Carry House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1680: built c.1880 Queen Anne plan, 3-bay center-hall with 2-story rear wing, balloon frame weatherboard, brick foundation, plain, extended south bay and cross gable, facade 2/2 sash except paired 1/1 in extended bay under single lintel, gable roofs standing-seam tin, gable-end interior chimneys tall stacks corbelled caps, rear wing first floor recessed under second forming ground porch. Photo view from northwest: cross-gabled extended bay, paired windows, centre door, north gable with 2 small attic windows, rear wing with open recessed ground floor, tall chimneys.

MATCH: TOP candidate chosen: named 'Wright-Carey House' (spelling variant of Wright-Carry), score 50.5, dist 13.1 m, area 154.1 m2. Identity high. Clark-Pratt House candidate rejected by name.
Chosen: 2fba306f-b136-47fe-aa9f-e9e819e4e490 v2, score 50.5, dist 13.1 m, area 154.1 m2, Overture height 4.997374057769775, name Wright-Carey House, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 13.1m', "name-sim 0.94 'Wright-Carey House'"]. NRHP point [-75.66509872699999, 39.22639060900008] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.66527844444445, 39.226536611111115), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.1 m, total 9.4 m. Eave 6.1/ridge 9.4 m, chimneys to 10.4 m, from 2-story photo; Overture height 5.0 m below eave.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: complex outline; main/extended-bay/rear-wing splits inferred from outline notches; facade orientation inferred from photo/street.

## Stage 5 fix (HELD judge KJ15, largest discrepancy)
Removed the unevidenced gabled south-side strip volume (foundation slab only remains on that outline strip); rear wing lowered to a shallow shed roof sloping down from the main block over the recessed ground porch (eave 5.0 m, upper windows lowered to match) instead of a full-height gable; added the two small north-gable attic windows and cross-gable attic window from the NW photo; extended-bay paired 1/1 windows modelled as a pair with wide muntin instead of one wide opening; brick foundation darkened from light trim; west and extended-bay south elevations given the documented bay rhythm. Render-checked vs nomination photo; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge — 83001383 Wright-Carry House (independent, KJ15)

Final scores: 2.5/3.0/3.0/3.5/3.0 = 3.0
Verdict: HELD
Largest discrepancy: An extra gabled south-side strip volume and a full-height gabled rear wing distort the plain Queen Anne massing; the photo rear wing is lower with a shallow/shed-like roof over the recessed ground porch.
footprintProblem: unsure-match

Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: high — chosen footprint is named 'Wright-Carey House' (spelling variant), score 50.5; identity is not the problem, decomposition of its complex outline is.
Justification: Extended south bay/cross gable, centre door, paired extended-bay windows (modelled as single wide openings without the wide muntin), recessed rear-wing ground floor with posts, and tall corbelled chimneys are all present in principle. But main/extended-bay/rear-wing/south-strip splits are inferred from outline notches, the south strip adds a house-like volume not evidenced in the northwest photo, and the rear wing roof is too tall/gabled. Attic windows are missing entirely (two small north-gable windows and the cross-gable attic window are key silhouette/opening details in the photo), and several elevations render blank. Weatherboard cream, standing-seam tin roof colour and plain trim suit the text; brick foundation is rendered as light trim. Footprint is filled rather than convincingly interpreted.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Long south elevation remains sparse (one window per floor) and the south outline strip is only a conspicuous dark foundation slab, so the complex outline decomposition is still not convincingly interpreted.
footprintProblem: unsure-match
Justification: Candidate verified identical to rounds/stage-5.gltf (sha256 match) and rendered against cache-K9 nomination photo/text. Stage-5 fix addressed the prior largest discrepancy in form: unevidenced gabled south-strip volume removed, rear wing lowered to a shallow shed roof over the recessed ground porch, north-gable attic pair and cross-gable attic window added, extended-bay paired 1/1 windows now paired with wide muntin, and brick foundation darkened — no added complexity without evidence and bay regularity improved. Massing/roof 3.5: plain Queen Anne main block, extended south bay/cross gable and low rear wing now match the northwest photo silhouette. Openings/bays 3.0: facade/attic/paired windows correct, but south and west elevations are still sparse/blank in render despite added rhythm windows. Features 3.5: recessed porch posts, tall chimneys, attic windows and paired bay present. Materials/color 3.5: cream weatherboard, tin-grey roofs and dark foundation suit text, though the slab reads oversized. Footprint fit 3.0: main/extended-bay/rear-wing/south-strip splits remain inferred from outline notches. Identity confidence: high — named 'Wright-Carey House' spelling variant; identity is sound, outline interpretation is the hold.
