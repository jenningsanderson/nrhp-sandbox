---
nrhp_ref: '82001658'
name: Smith, J. Homer, House
state: arizona
county: yuma
city: Yuma
address: 600 5th Ave.
gers_id: d1af398d-1770-4257-929d-f580b71153d4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.625528
lat: 32.7159409
eave_height_m: 5.3
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001658
sculpt: sculpt.py
anchor:
  lon: -114.625528
  lat: 32.7159409
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008f954eda0aa85cc07e0ba139a15b40405df3f45b05a85cc06ccec133a15b40406814dc5905a85cc0f37112efa55b4040d70231bf09a85cc070ef1af4a55b4040a2629cbf09a85cc02f90fbb1a45b40406616a1d80aa85cc0c44fd2b2a45b40408f954eda0aa85cc07e0ba139a15b4040
  bbox:
  - -114.6256624
  - 32.715857
  - -114.6253266
  - 32.716002
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001658 — Smith, J. Homer, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Two-story house, asymmetrical massing, irregular plan, core about 30ft wide x 45ft deep, brick first floor and frame upper, all stuccoed, gabled roofs with deep overhangs and exposed eave ends, louvered upper gable walls, largest roof extends across front covering entry porch and carport, additions made. Photo: broad front roof, porch columns, upper windows under eaves. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `d1af398d-1770-4257-929d-f580b71153d4` v4, score 90.0, dist 0.0 m,
area 474.7 m², height 4.562910079956055, sources ['Microsoft ML Buildings'], name None.
point-in-footprint; footprint 31x16m includes porch/carport/additions, modelled core plus front porch/carport mass within footprint.
Anchor = footprint ring vertex-mean (-114.62552800, 32.71594090), never the NRHP point [-114.62554483799994, 32.71597385100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×31.4 m frame (u at -90.1°, front E at +v);
   modelled main mass u -6.4..3.2, v -10.1..16.3 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Core cut to documented 30x45 ft (9.14x13.72 m, front-aligned) instead of 26 m modelled depth; front porch/carport roof re-spanned cleanly across core+carport below upper windows, louver moved to front gable wall.

Heights eave 5.3 m / total 7.2 m from nomination dimensions, story count and
photo proportion. Palette wall [0.84, 0.78, 0.68, 1], roof [0.5, 0.44, 0.38, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001658 Smith, J. Homer, House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Footprint (31x16 m/475 m2) includes porch/carport/additions; modelled depth far exceeds documented 30x45 ft core and front porch/carport roof overlaps messily
footprintProblem: merged

## Critique
Two-story stucco mass, deep-overhang gables, upper front windows, front roof across porch/carport on columns and louvered gable are present. Asymmetrical irregular plan is simplified to two rectangles; brick/frame floor distinction lost under stucco (documented as stuccoed, acceptable).

## Regression / detail check
Openings regular; exposed eave ends/louvers only token. Point-in-footprint identity strong, fit limited by merged additions.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: asymmetrical irregular plan is simplified and front porch/carport roof overshoots in render
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Core cut to documented 30x45 ft front-aligned, porch/carport roof re-spanned below upper windows, louver moved to front gable; two-story stucco mass, deep-overhang gables and porch columns present. Point-in-footprint but footprint includes additions.

Regression/detail check: Vs stage-3: core/roof/louver corrections; openings regular, no invented signage.
