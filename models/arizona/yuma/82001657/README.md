---
nrhp_ref: '82001657'
name: St. Paul's Episcopal Church
state: arizona
county: yuma
city: Yuma
address: 637 2nd Ave.
gers_id: d7d674d8-1e59-492a-ae79-12badd31764b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62168385
lat: 32.71525413
eave_height_m: 4.3
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001657
sculpt: sculpt.py
anchor:
  lon: -114.62168385
  lat: 32.71525413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000891e42a6c6a75cc052f8c7d68e5b4040e5f791b6cca75cc0abcdffab8e5b40403efbdbafcca75cc024dcbf0d8c5b4040e2218c9fc6a75cc05fc65e398c5b4040891e42a6c6a75cc052f8c7d68e5b4040
  bbox:
  - -114.6218697
  - 32.7152116
  - -114.621498
  - 32.7152966
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001657 — St. Paul's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Symmetrical church, rectangular plan, broad medium-pitch gable roof, roof and gable ends shingled, concrete-block rusticated walls, three small gabled dormers each roof side, stained-glass pointed-arch window in front pediment, shed roof over narthex and two side chambers below pediment, entry marked by ridge roof with expressed framing. Photo: steep front gable, entry porch, side dormers. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `d7d674d8-1e59-492a-ae79-12badd31764b` v4, score 26.5, dist 13.5 m,
area 306.1 m², height 3.9726650714874268, sources ['Microsoft ML Buildings'], name None.
assumptive nearest <=25m, elongated 35x9m footprint is church-like nave; identity_held.
Anchor = footprint ring vertex-mean (-114.62168385, 32.71525413), never the NRHP point [-114.62178149699997, 32.71509088100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8×34.7 m frame (u at 91.0°, front W at +v);
   modelled main mass u -4.2..4.2, v -15.3..15.3 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Dormers moved off the gable ends onto the long roof slopes (three per side, aligned with side windows); nave shortened at the rear within the oversize footprint, front-aligned.

Heights eave 4.3 m / total 7.6 m from nomination dimensions, story count and
photo proportion. Palette wall [0.58, 0.5, 0.43, 1], roof [0.4, 0.35, 0.3, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001657 St. Paul's Episcopal Church

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Elongated 8.5x30.5 m nave is too long/low for photo; three dormers per roof side are placed across the ends instead of along the long roof slopes
footprintProblem: too-big

## Critique
Front pointed-arch pediment window, entry door, gothic side windows, shed narthex roof and entry ridge roof exist in code, but render reads as a long shed: steep front gable, shingled gable ends and dormer rhythm do not register. Rusticated block palette plausible.

## Regression / detail check
Gothic openings regular; dormer placement is a silhouette/detail error, no spire invented (correct). Assumptive elongated footprint caps fit.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: nave remains long/low and steep front gable/shingled gable ends do not register vs photo
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Three dormers per side now sit on long roof slopes aligned with gothic side windows and nave shortened front-aligned within oversize footprint; pointed-arch pediment window, narthex shed and entry ridge roof present in specification.

Regression/detail check: Vs stage-3: dormer relocation/shortening only; dormers are dormers not spires, side windows regular.
