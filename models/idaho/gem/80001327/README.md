---
nrhp_ref: '80001327'
name: St. Mary's Episcopal Church
state: idaho
county: gem
city: Emmett
address: 1st St. at Wardwell Ave.
gers_id: 0d17add7-57c7-4766-a25e-178e2759448b
overture_version: 2
status: finished
held_reason: null
lon: -116.4977935
lat: 43.874046333
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001327
sculpt: sculpt.py
anchor:
  lon: -116.4977935
  lat: 43.874046333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f08b4b55da1f5dc022e3512ae1ef454048895ddbdb1f5dc022e3512ae1ef454030478fdfdb1f5dc0bce9961de2ef4540b8c83d5ddd1f5dc0ec6d3315e2ef4540d00a0c59dd1f5dc09a7b48f8deef454007ce1951da1f5dc06af7ab00dfef4540f08b4b55da1f5dc022e3512ae1ef4540
  bbox:
  - -116.497886
  - 43.873992
  - -116.4977
  - 43.874088
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001327 — St. Mary's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1886 frame nave moved 1928, wood-shingle siding, ell plan: main gabled block with eave returns facing north to First St, smaller gabled sacristy ell at left rear toward Wardwell, outset crenellated entrance tower at left front, half-hexagonal apse at back of nave, pointed-arch openings, large diamond-paned amber tripartite facade window, rectangular double doors in fictive lancet frame, round-headed nave/sacristy lights in pointed frames. 1962 Ashton House addition right side visually separable (not in chosen footprint). Photo 1 from northwest viewed (dark shingles, crenellated tower, sacristy ell left).

## Match decision

Chosen 0d17add7 point-in-footprint (true dist 0.0m recomputed), area 132.1m2, ell outline matching nave+sacristy; nearest other 804484eb 200.7m2 9.7m south rejected (separate building across). Original score/distM not trusted (offset bug).
Chosen GERS `0d17add7-57c7-4766-a25e-178e2759448b` v2, true dist 0.0 m, area 132.1 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.4977935, 43.874046333), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.9×10.6 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.4 m / total 7.0 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.36, 0.28, 0.22, 1], roof [0.3, 0.26, 0.23, 1], accent [0.88, 0.84, 0.76, 1], texture shingle.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): crenellated entrance tower rebuilt as 3.6x3.6 m square volume with merlons all sides (not slab); half-hexagonal apse with faceted cap; diamond tripartite facade window (3 pointed lights + disc); regular pointed sash. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): tower top solid cap raised near merlon tops (no hollow oversized ring, smaller thick merlons); nave roof steepened with thin eave + eave returns (not broad hip-like); plain pointed sash with banded heads, no star/X. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 80001327 St. Mary's Episcopal Church (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Crenellated entrance tower reads as a flat slab and half-hexagonal apse/diamond tripartite window are weak or missing
footprintProblem: none

Photo: dark shingled ell-plan nave, sacristy ell, crenellated left-front tower, pointed openings. Ell footprint (132.1 m2, point-in) fits well and massing is close; identity features need work. Fix: tower volume/crenellation, apse, regular pointed sash.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: square crenellated tower, apse and diamond tripartite window now present (no regression vs stage-3 slab tower), but tower top is a hollow oversized merlon ring, nave roof reads broad hip-like vs steep gable with eave returns, and pointed sash carry star/X mullions
footprintProblem: none — 132.1 m2 point-in ell outline matches nave+sacristy plan

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: facade tripartite pointed lights with disc, crenellated tower, sacristy ell and plain pointed sash now read in elevation with no regression; largest gap is broad/shallow nave roof and squat tower top vs steep gable with eave returns in photo
footprintProblem: none — 132.1 m2 point-in ell outline matches nave+sacristy plan
