---
nrhp_ref: '82001655'
name: Roosevelt School
state: arizona
county: yuma
city: Yuma
address: 201 6th St.
gers_id: e260e425-ec5f-4ee8-b662-10ddee7f1824
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62641626
lat: 32.71825752
eave_height_m: 3.9
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001655
sculpt: sculpt.py
anchor:
  lon: -114.62641626
  lat: 32.71825752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000224f92ae19a85cc069e388b5f85b4040274badf71ba85cc0936236b7f85b40401b2ac6f91ba85cc0c20b6cdfed5b40409e9218a91ca85cc057cb42e0ed5b404068f283a91ca85cc0a540b0f4eb5b4040336c94f51ba85cc01081d9f3eb5b4040fecbfff51ba85cc0e749e361eb5b40409ab0a2ab19a85cc0bdca3560eb5b4040cf5037ab19a85cc05c887a66ee5b404012ed743117a85cc09e49f663ee5b4040d822b3c414a85cc074ca4862ee5b40406ce289c514a85cc08e469968eb5b4040260eea6c12a85cc064c7eb66eb5b4040260eea6c12a85cc022beb8f9eb5b4040c7084db711a85cc08dfee1f8eb5b4040fda8e1b611a85cc0ec8a19e1ed5b4040322fd16a12a85cc0804af0e1ed5b40403e50b86812a85cc057d4bbd3f85b404001a260c614a85cc0815369d5f85b4040cc01ccc614a85cc08f835cf3f45b4040edaefdae19a85cc0e281b7f6f45b4040224f92ae19a85cc069e388b5f85b4040
  bbox:
  - -114.6267494
  - 32.7181206
  - -114.6260812
  - 32.7185313
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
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

# 82001655 — Roosevelt School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Single-story brick school, red tile gabled roofs with projecting eaves, H-shaped plan 150x168ft overall, large groups of wood-framed windows, main entry portico resembling cut stone in broken course with Spanish Baroque profile and semicircular arch repeated in rear arcades. Photo: distant view across lawns. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `e260e425-ec5f-4ee8-b662-10ddee7f1824` v2, score 90.0, dist 0.0 m,
area 1872.8 m², height 6.097552299499512, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
point-in-footprint; footprint 63x45m is H-plan with later links, modelled as three gabled masses within footprint, openings on modelled walls.
Anchor = footprint ring vertex-mean (-114.62641626, 32.71825752), never the NRHP point [-114.62639135299997, 32.71824427800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 62.6×45.4 m frame (u at 179.9°, front S at +v);
   modelled main mass u -30.1..-12.6, v -29.4..14.2 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Entry portico moved from the west-wing front line to the central mass front in the H recess (cap, profile band, columns, arch on central wall, steps); single sparse openings replaced with documented large window groups (triples) and rear arcade extended to five arches.

Heights eave 3.9 m / total 5.9 m from nomination dimensions, story count and
photo proportion. Palette wall [0.6, 0.4, 0.33, 1], roof [0.62, 0.3, 0.22, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001655 Roosevelt School

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Entry portico cap/columns/arch are placed at west-wing front (U0..U1,V1), detached from central mass front, and large grouped windows are reduced to single sparse openings
footprintProblem: complex

## Critique
H-plan three gabled red-tile masses within point-in-footprint outline and brick palette are broadly right, but overall proportions (60x44 m modelled vs 150x168 ft documented) and low eaves flatten the school. Spanish Baroque portico profile and rear arcades are not recognisable; rear arches exist in code only as three openings.

## Regression / detail check
Openings are regular but far too sparse for documented window groups; no spurious chimney/dormer. Portico misplacement is the key detail failure.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: modelled proportions and low eaves flatten the school vs documented 150x168 ft H-plan; Spanish Baroque portico profile is token
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Portico moved to central mass front in H recess with cap/profile/columns/arch/steps; large triple window groups and five rear arcade arches replace sparse singles. Point-in-footprint H outline and red-tile gabled masses broadly right.

Regression/detail check: Vs stage-3: portico relocation and documented window grouping; arches regular, no invented signage/finials.
