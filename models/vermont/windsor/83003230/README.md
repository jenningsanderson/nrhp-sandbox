---
nrhp_ref: '83003230'
name: Harrington House
state: vermont
county: Windsor
city: Bethel
address: River St. and VT 107
gers_id: 4633cee5-42d4-40a8-893a-cd05fcc48f97
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Gabled pavilions/bargeboards,
  shingled tower story, four chimneys, porch wrap and rear sash added, no regression in features; still
  held: main/wing remain oversized merged masses with messy intersecting roofs, white dormer blobs, a
  floating chimney fragment and dark tower.'
lon: -72.63172881428571
lat: 43.8215077
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003230
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Gabled pavilions/bargeboards,
    shingled tower story, four chimneys, porch wrap and rear sash added, no regression in features; still
    held: main/wing remain oversized merged masses with messy intersecting roofs, white dormer blobs,
    a floating chimney fragment and dark tower.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2.5
footprint_problem: footprint merges main+wing+tower; sub-blocks + tower modelled
sculpt: sculpt.py
anchor:
  lon: -72.63172881428571
  lat: 43.8215077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000fce99a24712852c03b9d75d723e94540e42032f66f2852c0e3433f0922e94540680586ac6e2852c08363e0ca23e94540a4ada5db6d2852c00043458b22e945406a1492cc6a2852c0872e4db626e945403a45a22b6c2852c09e222ccf28e94540c889c0a26c2852c0d4f36e2c28e9454045d61a4a6d2852c02634492c29e94540b044566d6d2852c06ecca1fb28e945401bb391906d2852c09246600729e945409e639baf6d2852c0d307dc0429e945408061f9f36d2852c05057d2e528e945401b6bda206e2852c0d982948e28e945402187d2286e2852c00fb0fb3328e9454074f85a866e2852c0c85f5ad427e9454044b9d9c46e2852c0fd440a0a28e94540f1ff99f76e2852c08cfff11428e94540982a62226f2852c0bc838e0c28e94540f7d3da8f6f2852c02de34b4d27e94540d3591c846f2852c093944fea26e94540b59f31386f2852c0574e8c7626e94540fce99a24712852c03b9d75d723e94540
  bbox:
  - -72.6319057
  - 43.8213512
  - -72.6315185
  - 43.821569
publishable: false
---

# 83003230 — Harrington House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.7/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Wood-frame mostly clapboard main block 2.5 stories hipped+gabled asphalt roof, granite foundation, similar-scale gable wing west (Section 7).
- Three-story octagonal northeast tower high pyramidal roof, shingled third story 16/1 sash; gabled pavilions southeast/south, imbricated shingles, bargeboards.
- Deep five-bay front porch wrapping southeast, pedimented dormers, four brick chimneys corbeled caps. Photos viewed.

## Match decision

confident (named, point-in-footprint, score 115). Chosen 4633cee5-42d4-40a8-893a-cd05fcc48f97 score 115.0, dist 0.0m,
area 378.9m2, Overture height 10.9, name 'Harrington House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Harrington House'"]. Anchor = footprint ring vertex-mean
(-72.63172881428571, 43.8215077), never the NRHP point [-72.63171740999996, 43.821416311000064].
Footprint problem: footprint merges main+wing+tower; sub-blocks + tower modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/hip 11.2m, tower 15.2m; Overture height 10.9m.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Gabled pavilions with bargeboard brackets built on the southeast/south front, octagonal tower given its shingled third story with tall narrow sash, four corbeled brick chimneys (three added, bases into the roof), deep front porch given rails and a southeast wrap, rear dormers and sash so the rear elevation is not blank, granite foundation band; main/wing partition marked.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
