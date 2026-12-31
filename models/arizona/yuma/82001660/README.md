---
nrhp_ref: '82001660'
name: Yuma City Hall
state: arizona
county: yuma
city: Yuma
address: 181 W. 1st St.
gers_id: 2de02bb4-0ec0-4ec4-b423-55118b0f1f37
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62165668
lat: 32.72570389
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001660
sculpt: sculpt.py
anchor:
  lon: -114.62165668
  lat: 32.72570389
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000c4f1d7bfc6a75cc040a951a3eb5c4040ec055559caa75cc0b1ee6998eb5c40408de61258caa75cc0e2a65027ea5c4040bcf4e5bbcaa75cc04de77926ea5c40409e961fb8caa75cc00d1e0137e65c40409ec431dccaa75cc00d1e0137e65c4040e085add9caa75cc086a28a2ce35c4040863aac70cba75cc05c23dd2ae35c4040c8fb276ecba75cc0f9dfa52fdf5c4040b63412fccaa75cc08e9f7c30df5c404021753bfbcaa75cc09434da05de5c4040f32785d4c8a75cc07df20b0ade5c40404141cea0c6a75cc023efc110de5c4040a06010a2c6a75cc01150864fdf5c404065315640c6a75cc03acf3351df5c4040a1ede247c6a75cc01928df22e65c4040b2b4f8b9c6a75cc0efa83121e65c4040c4f1d7bfc6a75cc040a951a3eb5c4040
  bbox:
  - -114.621792
  - 32.7255256
  - -114.6214753
  - 32.7259411
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001660 — Yuma City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Two-story reinforced-concrete city hall, symmetrical massing, plan about 90x40ft, hipped clay-tile roof, bracketed cornice, facade windows discrete but in implied horizontal groupings, string course at bottom of second-story windows, ornament panels between window bands, columned entry projecting slightly. Photo: long two-story facade, tile hip, regular window bands. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `2de02bb4-0ec0-4ec4-b423-55118b0f1f37` v2, score 24.3, dist 37.6 m,
area 1165.6 m², height 5.1168060302734375, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Old Yuma City Hall.
identity_held: point-in-footprint a1af2080 rejected (John M. Roll US Courthouse, 4240m2, wrong building); reassigned to 2de02bb4 named Old Yuma City Hall 37.6m west, merged 30x46m complex; modelled documented 90x40ft block at its south/front edge.
Anchor = footprint ring vertex-mean (-114.62165668, 32.72570389), never the NRHP point [-114.62107486399998, 32.72562795700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×45.8 m frame (u at 180.4°, front S at +v);
   modelled main mass u -15.7..11.5, v 5.9..19.2 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Block trimmed to documented 90x40 ft depth (12.19 m, front-aligned in merged complex); documented ornament panels added between front window bands. Merged-footprint identity remains held.

Heights eave 7.0 m / total 9.2 m from nomination dimensions, story count and
photo proportion. Palette wall [0.86, 0.8, 0.7, 1], roof [0.62, 0.32, 0.24, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001660 Yuma City Hall

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Reassigned named footprint is a merged 30x46 m complex (score 24.3); documented 90x40 ft block is modelled at its edge, identity_held
footprintProblem: merged

## Critique
Model itself matches photo well: two-story symmetrical block, hipped clay-tile roof, bracketed cornice, string course, regular two-floor window bands with central entry and columned projection. Ornament panels between bands missing.

## Regression / detail check
Window bands regular and grouped as documented; no spurious chimney/dormer/signage. Footprint fit fails pass bar on merged complex.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: reassigned named footprint is a merged 30x46 m complex; documented block modelled at its edge, identity_held
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Block trimmed to documented 90x40 ft depth and ornament panels added between front window bands; symmetrical two-story mass, hipped clay-tile roof, bracketed cornice, string course and columned entry match photo well.

Regression/detail check: Vs stage-3: depth/ornament corrections; window bands regular, entry projection not over-complicated.
