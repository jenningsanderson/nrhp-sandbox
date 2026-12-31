---
nrhp_ref: '98001149'
name: Marsh, Joseph and Daniel, House
state: vermont
county: Windsor
city: Hartford
address: 64 Dewey's Mill Rd.
gers_id: 9f4d2ed7-88ba-4138-8432-855cc0af9fd3
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Main block partitioned,
  woodshed/addition distinguished with thinned fenestration, gabled entrance porch and tall raised foundation
  added, no regression; still held: assumptive merged footprint (score 5.1), sash rust-brown and dense,
  foundation is a red band.'
lon: -72.39636943333333
lat: 43.648507725
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001149
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Main block partitioned,
    woodshed/addition distinguished with thinned fenestration, gabled entrance porch and tall raised foundation
    added, no regression; still held: assumptive merged footprint (score 5.1), sash rust-brown and dense,
    foundation is a red band.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 1.5
footprint_problem: assumptive match (score 5.1); merged footprint sub-blocks, flagged for judge
sculpt: sculpt.py
anchor:
  lon: -72.39636943333333
  lat: 43.648507725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000fa168c005d1952c00a40ed0104d3454024511ecc5c1952c02dfc2a0a05d345405f4f2ad05d1952c01516815605d345405f4f2ad05d1952c03fc3407c05d3454071e82d1e5e1952c03fc3407c05d34540761b2f385e1952c01b07037404d34540a08037ee5e1952c045b4c29904d345407c79a63c5f1952c0ff3b478902d34540cf43b7a8601952c010035dfb02d34540d476b8c2601952c06a4e5e6402d34540d476b8c2601952c017f4de1802d34540c3ddb474601952c0ed461ff301d3454023a70aa15e1952c0dc7f098101d34540d565e7235f1952c0783cd285fdd245409434da055e1952c06775bc13fdd2454089ced7d15d1952c0bacf3b5ffdd245404dfb41b85d1952c0c5ed8623fed24540c4bb12375d1952c076fc170802d34540d0dcf9345d1952c0ed74311702d34540716193eb5c1952c076fc170802d34540a777f17e5c1952c0c3c771f101d345401ed9017c5c1952c023febc0402d34540d1b1834a5c1952c03ade2e4503d34540d1b1834a5c1952c0e0922ddc03d34540fa168c005d1952c00a40ed0104d34540
  bbox:
  - -72.3965308
  - 43.6483483
  - -72.396258
  - 43.6486049
publishable: false
---

# 98001149 — Marsh, Joseph and Daniel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.3/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1793 house 2.5-story 5x2-bay clapboard gable Georgian/Federal main block, post-and-beam brick nogging, brick-faced concrete foundation after 1960 move (Section 7).
- Former woodshed two-story gable + 1979 2.5-story 7x2-bay clapboard addition east.
- House moved 15ft north/84ft west, raised nine feet. Photos viewed.

## Match decision

weak-assumptive defensible: sole near candidate 34.9m, 260m2 merged main+woodshed+addition; next candidates >200m. Chosen 9f4d2ed7-88ba-4138-8432-855cc0af9fd3 score 5.1, dist 34.9m,
area 260.3m2, Overture height 9.2, name None,
evidence []. Anchor = footprint ring vertex-mean
(-72.39636943333333, 43.648507725), never the NRHP point [-72.39691537199997, 43.64866352900003].
Footprint problem: assumptive match (score 5.1); merged footprint sub-blocks, flagged for judge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.8m; Overture height 9.2m.
4. Judge gate (stage 3, HELD mean 2.3/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Main 5x2-bay block partitioned inside the stretched merged footprint (woodshed segment distinguished in trim at the west end, 1979 addition fenestration thinned to a regular 7x2 rhythm with bay partitions), entrance porch rebuilt gabled with columns, rails and pilasters, tall brick-faced raised foundation with basement windows and steps showing the moved/raised house.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
