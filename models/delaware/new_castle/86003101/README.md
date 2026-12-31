---
nrhp_ref: '86003101'
name: T. Pierson Farm
state: delaware
county: new_castle
city: Newark
address: Southwood Rd.
gers_id: 7d5de929-d02c-44aa-af31-72a862039238
overture_version: 4
status: held
lon: -75.7154136
lat: 39.7900585
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003101
anchor:
  lon: -75.7154136
  lat: 39.7900585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000460fd7c5c8ed52c08363e0ca23e543406ecacb50cbed52c01a91836d1fe54340457f68e6c9ed52c0c1093b7b1de543401dc4735bc7ed52c02adc97d821e54340460fd7c5c8ed52c08363e0ca23e54340
  bbox:
  - -75.7155344
  - 39.7899622
  - -75.7152928
  - 39.7901548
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

# 86003101 — T. Pierson Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1810 two-story two-bay rubble fieldstone house, late-19th-c. two-story three-bay whitewashed weatherboard frame wing on east endwall making five-bay facade with center crossgable, stuccoed stone facade, 2/2 sash, paneled/louvered shutters, gable-end bay window on frame wing, full-facade shed porch later glazed (trimmed rafters, chamfered posts), one-story rear lean-to on frame wing (Text Sec.7; Photo 12 dwelling from southwest, Photo 13 barn). Barn/outbuilding not modelled.

MATCH: REASSIGNED: top candidates are farm-complex buildings north/west (213-245m2, irregular/barn-scale; barn Photo 13 with cupola). Chosen candidate 3, score 32.8, 37.2m, clean 19.8x9.9m rectangle (198.4m2) southmost toward Southwood Rd, long axis NE-SW, size fits stone+frame house with glazed porch and rear lean-to. Identity moderate; anchor unverified.

Chosen GERS 7d5de929-d02c-44aa-af31-72a862039238 v4, score 32.8, dist 37.2 m, area 198.4 m2, Overture height 4.969866752624512, name None, evidence ['polygon-overlap 1.00 of footprint']. NRHP point [-75.71552936382889, 39.79047008838914] (never the anchor). Anchor = footprint ring vertex-mean (-75.7154136, 39.7900585), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4/ridge 9.6m from Photo 12 proportions; Overture height 4.97m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Stage 5 fix (fixer NF32, judge NJ29 HELD 3.1)
Largest discrepancy (glazed porch as solid near-black accent wall): solid accent
porch walls removed; porch is now a white trim knee wall (0-0.45 m), white beam,
thicker white posts, and separated dark glazing panels (front + end returns) with
the facade visible between, per Photo 12. Related: wall texture stone -> stucco
and wall colour lightened for the stuccoed stone facade; dark shutters added
flanking the five upper facade windows; center crossgable projected deeper
(v -3.7 -> -3.95) with its gable window added. Render checked.
`rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp verified).

## Judge reviews

# Judge review — 86003101 (separate critical judge NJ29, did not sculpt)

Final scores: 3.5/3.5/3.0/2.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: The glazed full-facade porch is a solid near-black accent wall band across the whole facade, instead of white chamfered posts and glazing (Photo 12).
footprintProblem: unsure-match

Identity: moderate only. Barn-scale candidates were rightly rejected, but the chosen clean 19.8 x 9.9 m rectangle 37.2 m from the NRHP point is an inference from size/position toward Southwood Rd, with no name evidence; anchor unverified.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): stone two-bay block plus whitewashed frame three-bay wing, center crossgable, gable-end bay, rear lean-to and regular five-bay rhythm are all present and openings do not overlap. The crossgable reads as a shallow applied box, shutters are absent, and the materials palette fails at the facade: stone texture covers the stuccoed stone facade, and reusing the dark accent for the glazed porch turns the lightest, most transparent element into the darkest solid mass in the model. The rectangular footprint evidently merges house, porch and lean-to, and the model fills it exactly.

## Re-judge (independent re-judge NR25, did not sculpt/fix; stage-5 candidate cmp-verified byte-identical to rounds/stage-5.gltf)

Re-judge scores: 3.5/3.0/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The center second-floor facade window and its shutters (u=0.3, on the main facade plane) are buried inside the deeper stage-5 crossgable projection, leaving the center bay blank above the porch except for the small gable window.
footprintProblem: unsure-match

Identity: moderate only — barn-scale candidates rightly rejected, but the chosen 19.8 x 9.9 m rectangle 37.2 m from the NRHP point is inferred from size/position toward Southwood Rd with no name evidence; anchor unverified.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stone two-bay block plus whitewashed frame three-bay wing, deeper center crossgable, gable-end bay and rear lean-to give correct overall massing. The stage-5 porch fix works — white knee wall, beam and posts with separated dark glazing panels and facade visible between, per Photo 12 — and crossgable gable window and upper shutters were added. But openings regress/stay flawed at the center bay as above, lower-floor shutters are absent, and the porch door overlaps a glazing panel. Materials scored from sculpt.py palette, not the beige flat render: stucco texture now correct for the stuccoed stone facade, white trim frame wing/porch, dark accent shutters/glazing; however the tan wall [0.72,0.64,0.52] also covers the exposed rubble-stone gable/rear of Photo 12, losing that contrast. Rectangular footprint evidently merges house, porch and lean-to and the match is unconfirmed, so footprint fit stays 3.0. Mean below the 3.5 pass bar.
