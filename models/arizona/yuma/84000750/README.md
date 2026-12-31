---
nrhp_ref: '84000750'
name: Lee Hotel
state: arizona
county: yuma
city: Yuma
address: 390 Main St.
gers_id: 7874d009-b5a2-4f0d-9a2a-437497af28c1
overture_version: 2
status: held
held_reason: identity reassigned by size
lon: -114.61807728
lat: 32.72119811
eave_height_m: 7.0
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000750
sculpt: sculpt.py
anchor:
  lon: -114.61807728
  lat: 32.72119811
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000003249a4091a75cc0ee1dda6c515c4040e652a6e290a75cc092d15c024b5c4040dd1b8d8d8aa75cc074fa30314c5c404095c84ff48aa75cc053c9a596525c4040a583f57f8ea75cc071581af8515c404087252f7c8ea75cc012c6aa9c515c4040f8640ffe8fa75cc0d0a80a57515c4040b6a3930090a75cc0d0042f9f515c404003249a4091a75cc0ee1dda6c515c4040
  bbox:
  - -114.6182405
  - 32.7210391
  - -114.6178316
  - 32.7212704
publishable: false
footprint_problem: none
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
  held_reason: identity reassigned by size
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000750 — Lee Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Two-story reinforced-concrete hotel, rectangular plan 115x70ft, flat roof concealed by equidistant stepped parapets with ornamental plaster cartouche, second story projects over first at front on piers, casement windows separated by small rectangular windows at front and by arched openings with iron balconets at north/south facades, belt course across building. Photo: stepped parapets, projecting upper front, arched side windows. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `7874d009-b5a2-4f0d-9a2a-437497af28c1` v2, score 3.4, dist 36.6 m,
area 780.3 m², height 7.226802825927734, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
identity_held: nearest e7139587 (27.8m2) rejected as wrong/tiny; reassigned to 7874d009 (780m2, 38x26m, h7.2) by 115x70ft=748m2 size convergence, paired with post office taking Gowan footprint north of it.
Anchor = footprint ring vertex-mean (-114.61807728, 32.72119811), never the NRHP point [-114.61863088399997, 32.72125310800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×36.5 m frame (u at 96.3°, front W at +v);
   modelled main mass u -15.6..5.4, v -20.4..13.9 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Front moved to the long wall (115 ft side): projecting second story on piers, stepped parapets, casement/small-window rhythm and door now span the long front; arched openings on the north/south short ends. Axes no longer swapped.

Heights eave 7.0 m / total 7.9 m from nomination dimensions, story count and
photo proportion. Palette wall [0.82, 0.76, 0.66, 1], roof [0.55, 0.5, 0.45, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 84000750 Lee Hotel

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Modelled front width/depth axes are effectively swapped vs documented 115x70 ft plan, so projecting upper front and stepped parapets span the short side
footprintProblem: none

## Critique
Two-story flat-roof block, second story projecting on piers, stepped parapets with cartouche disc, belt course, casement + small rectangular front windows and arched side windows with balconet implication are present in code (front on far side of render). Identity is size-convergence reassignment.

## Regression / detail check
Opening rhythm regular, arched sides vs flat front correct; cartouche simplified to disc, signage correctly absent.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: identity rests on size-convergence reassignment and projecting front renders messy; cartouche is token
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Front moved to long 115 ft wall: projecting second story on piers, stepped parapets, casement/small-window rhythm and door span long front, arched openings on short ends, belt course present. Footprint area/height converge with documented 115x70 ft.

Regression/detail check: Vs stage-3: axis correction only in composition; arched side windows regular, no signage lettering invented.
