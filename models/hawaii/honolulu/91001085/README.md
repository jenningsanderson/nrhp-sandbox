---
nrhp_ref: "91001085"
name: "Kelly, John and Kate, House"
state: hawaii
county: Honolulu
city: Honolulu
address: "4117 Blackpoint Road"
gers_id: 9a92eb2d-c0ea-44ff-b9a3-d4c689ef6ecf
status: held
held_reason: "footprint choice vs higher-scoring 106.7 m2 candidate unverified; lanai/balcony barely legible"
footprint_problem: unsure-match
lon: -157.79261094999998
lat: 21.2577625375
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001085
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "footprint choice vs higher-scoring 106.7 m2 candidate unverified; lanai/balcony barely legible"
  review_status: "independent re-judge after stage-5 fix (rejudge-6.json); see JUDGE.md"
  evidence_label: "nomination Text Section 7 + Photo 1 (NPS cache) viewed vs fresh render; rebuild exit 0, candidate hash = rounds/stage-5.gltf"
sculpt: sculpt.py
anchor:
  lon: -157.79261094999998
  lat: 21.2577625375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000009000000f40e01d15db963c06daef5a0fb413540ca75ae835eb963c015dff53efa4135407649415c5eb963c07c88fce9f5413540456458c55bb963c01af8510dfb413540b0d293e85bb963c0fb8a7fe9fe4135400f20e80d5cb963c0d1afad9ffe413540b02eb8305cb963c0b747ca7102423540ac5f9fef5db963c0c501f4fbfe413540f40e01d15db963c06daef5a0fb413540
  bbox: [-157.7927874, 21.2576586, -157.7924525, 21.2578498]
publishable: false
---

# 91001085 - Kelly, John and Kate, House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/ plus stage-5 fix, rendered
render.png and compared with photo evidence. No generic generator, no
photo textures. County index/README are the coordinator's; not touched.

## Evidence

Nomination Text Section 7 read in full (cache) + Photo 1 viewed (looking south, garage under front wing, deep shade). Text: rambling 2-story Craftsman frame house, dark brown cut-shingle siding, composition-shingle hip roofs with overhanging eaves/exposed rafters, lava-rock foundation; profile two hip roofs -- main 2-story body and equally large offset 1-story front wing with garage below; brick wall along side of wing to covered entry lanai paved with Chinese granite, large frosted plate-glass studio window in lanai back wall, dining-nook bay window (casements boarded), front-wing balcony and 2nd-story lanai both with wood balustrade/bamboo trim, large plate-glass lanai studio window, sliding and 1/1 double-hung windows.

## Match

Chosen footprint is the second-ranked candidate (389.4 m2, score 36.5, 3.5 m) over the top candidate (106.7 m2, score 38.2, 1.8 m); no justification was recorded by the original sculptor and none is invented here -- identity/extent unverified, flagged unsure-match. Wing/main split within footprint inferred. FOOTPRINTS/GERS unchanged in fix round.

## Stages

1. Massing: main body + offset front wing, two hip roofs, lava foundation.
2. Openings/features: garage, entry lanai, lanai/balcony, studio glass.
3. Materials/refinement: exposed-rafter brackets, bands, steps; candidate judged HELD (mean 2.70).
5. Fix round (judge HELD mean 2.70, largest discrepancy massing proportions; verdict stays HELD pending independent re-judge): main/wing split rebalanced toward equally large masses within the same footprint (main u -2..15.1, wing u -18.8..-2 and deeper), both hips steepened with 1.0 m overhanging eaves and exposed rafters; covered 2nd-story lanai made legible (posts to eave, bamboo-trim rail line), wing balcony lengthened; X-muntin windows replaced with narrow sliding/1-over-1 sash; large frosted and plate-glass studio windows enlarged; dining-nook bay window and brick wing wall added; Chinese-granite paving joints, lava foundation band; legacy stage parameters removed.

## Palette / heights

Wall [0.32, 0.22, 0.16, 1], roof [0.25, 0.23, 0.22, 1], accent [0.16, 0.13, 0.11, 1], texture shingle.
Eave 6.2 m, total 9.4 m (see sculpt.py; estimated from
text/photo proportions against footprint except where text dimensions noted).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 2.70, verdict HELD.
Full scores, largest discrepancy and fix instructions in JUDGE.md.
No final verdict/score for the stage-5 fix -- independent re-judge follows.

## Gaps

Footprint problem: unsure-match (second-ranked candidate, unjustified). Rear/side openings regularised inference; colours from text (dark brown shingle), roof/trim assumed.
