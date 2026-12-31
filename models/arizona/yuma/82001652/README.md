---
nrhp_ref: '82001652'
name: Pauley Apartments
state: arizona
county: yuma
city: Yuma
address: 490 W. 1st St.
gers_id: 65705180-e413-4fc9-89f7-0e478f4bfb38
overture_version: 2
status: held
held_reason: pair of footprints, primary GERS north
lon: -114.62559542
lat: 32.72498572
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001652
sculpt: sculpt.py
anchor:
  lon: -114.62559542
  lat: 32.72498572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000d6146c208a85cc0758d3b4aca5c4040c683d2bc08a85cc0433fae68ce5c40408f2221800aa85cc0ea3b646fce5c40404e61a5820aa85cc05ccf6b47cc5c40409081e1010aa85cc09d90e744cc5c40404ec065040aa85cc0f20a444fca5c40400d6146c208a85cc0758d3b4aca5c4040
  bbox:
  - -114.6256415
  - 32.7249234
  - -114.6255333
  - 32.7250499
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: pair of footprints, primary GERS north
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001652 — Pauley Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

1926 pair of nearly identical two-story frame Prairie-influenced apartment buildings, each L-plan about 40x30ft, copper-clad intersecting major/minor hipped roofs, eyebrow ventilator on front roof plane, vertical windows banded horizontally, recessed front porch under roof/second-story massing with flat and arched openings, molding between stories, balustrade segment. Photo: both buildings from street corner. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `65705180-e413-4fc9-89f7-0e478f4bfb38` v2, score 36.1, dist 3.9 m,
area 120.9 m², height 5.229555130004883, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
score>=34 nearest is north building; pair's second footprint 877bd900 immediately south modelled as second mass (FOOTPRINTS lists both), primary GERS is north building.
Anchor = footprint ring vertex-mean (-114.62559542, 32.72498572), never the NRHP point [-114.62551666099995, 32.72508102100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9×10.1 m frame (u at 89.5°, front W at +v);
   modelled main mass u -6.4..6.6, v -5.5..4.0 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Both buildings remodelled as L-plans: rear block + front wings with recessed porch (arch entry on recess back wall, columns, beam) under full-width second story; intersecting minor hip added and eyebrow ventilator widened on the front roof plane.

Heights eave 5.6 m / total 7.4 m from nomination dimensions, story count and
photo proportion. Palette wall [0.82, 0.76, 0.66, 1], roof [0.55, 0.42, 0.3, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001652 Pauley Apartments

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Documented L-plans and recessed front porches are modelled as plain rectangular blocks; intersecting hip roofs and eyebrow ventilator barely read
footprintProblem: complex

## Critique
Pair of two-story hip-roofed blocks with banded vertical windows on both floors, arched central entries, story molding and balustrade segment are present. Copper-clad roof colour is approximated. Recessed porch/arch/flat opening mix is largely lost.

## Regression / detail check
Window banding is regular on both buildings; eyebrow ventilator is a plain box, not a dormer. Second footprint modelled, primary GERS is north building.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: recessed L-plan porches are on the far side and read weakly; copper roof colour is approximated
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Both buildings remodelled as L-plans with recessed porch/arch entry/columns under second story, intersecting minor hips and widened eyebrow ventilator; banded vertical windows, story molding and balustrade present.

Regression/detail check: Vs stage-3: documented L/porch/hip/eyebrow corrections; window bands stay regular, no signage invented.
