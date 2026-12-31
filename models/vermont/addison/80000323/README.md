---
nrhp_ref: '80000323'
name: District School No. 1
state: vermont
county: Addison
city: Panton
address: Lake Rd.
gers_id: 802cba74-db9a-44ae-bdd6-eeb532fdb1a8
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Documented 25x31ft
  plan, true diamond gable stones with returns and ruined privy stub walls fix the stage-3 square-block/disc/solid-shed
  discrepancy; still held because identity remains assumptive-reassigned 186.3m from the NRHP point (footprint
  fit 2.0) and openings are generic.
lon: -73.366456625
lat: 44.126083275
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000323
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Documented 25x31ft
    plan, true diamond gable stones with returns and ruined privy stub walls fix the stage-3 square-block/disc/solid-shed
    discrepancy; still held because identity remains assumptive-reassigned 186.3m from the NRHP point
    (footprint fit 2.0) and openings are generic.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: 'weak match: point error/identity assumptive for judge'
sculpt: sculpt.py
anchor:
  lon: -73.366456625
  lat: 44.126083275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dc65bfee745752c0e9a45247221046403c461e2d735752c0cb2f833122104640902d701e735752c0766d6fb72410464065eda5df745752c0ff2268cc24104640dc65bfee745752c0e9a4524722104640
  bbox:
  - -73.366512
  - 44.1260435
  - -73.3664013
  - 44.126123
publishable: false
---

# 80000323 — District School No. 1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- District School No.1 Panton: 1-story stone schoolhouse 25x31ft, 2x2 bays, rubble foundation, gable end west on Lake Road, asphalt shingle roof, gable returns (Sec.7).
- Rubble Black River limestone walls, diamond-shaped stone at each gable peak, half-story privy east side largely gone.

## Match decision

assumptive-reassigned: NRHP point 186m from chosen 802cba74 whose 73.4m2 area matches documented 25x31ft (72m2); identity flagged. Chosen 802cba74-db9a-44ae-bdd6-eeb532fdb1a8 score 0.0, dist 186.3m,
area 73.4m2, Overture height 3.0707693099975586, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.366456625, 44.126083275), never the NRHP point [-73.36437300699998, 44.126944233000074].
Footprint problem: weak match: point error/identity assumptive for judge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.4m/ridge 6.0m; Overture height 3.07m is eave ML.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.0). Identity: assumptive-reassigned (score 0.0, dist 186.3m, area matches documented plan).
Largest discrepancy: Identity is assumptive 186m from the NRHP point; square 8.6x8.6m block vs documented 25x31ft, diamond gable stones are discs, and the largely-gone privy is rebuilt as a solid shed addition.

Stage-5 changes, addressing that discrepancy first: Square block resized to the documented 25x31 ft (7.6x9.4 m) plan; disc gable stones replaced by true diamond-shaped stones with trim surround at each gable peak plus gable returns; largely-gone privy reduced from a solid shed addition to low ruined stone stub walls. Identity remains assumptive at 186 m, as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
