---
nrhp_ref: '82000387'
name: Scott, Josiah, House
state: idaho
county: jefferson
city: Annis
address: SW of Annis
gers_id: 2eb5742e-bb2a-4507-b216-42fe3b4c8fd2
overture_version: 2
status: finished
held_reason: null
lon: -111.951414217
lat: 43.720316967
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000387
sculpt: sculpt.py
anchor:
  lon: -111.951414217
  lat: 43.720316967
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000021675023e3fc5bc0565f025c35dc4540f038a000e5fc5bc074a6bf4d35dc4540971e4df5e4fc5bc0f862395332dc4540c701aa6ee4fc5bc04b61945632dc4540623fd532e3fc5bc0b19cce5f32dc4540c74cfd17e3fc5bc0455ca56032dc454021675023e3fc5bc0565f025c35dc4540
  bbox:
  - -111.9514772
  - 43.7202858
  - -111.9513607
  - 43.7203784
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82000387 — Scott, Josiah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1908-10 one-and-a-half-story Colonial Revival house of local Menan Butte tuff in two grey shades, lighter stone quoins/sills/lintels/foundation, central cubically-massed section with steep hipped roof, gabled ells projecting front and west, half-story dormers front/east/rear, gables with fully returned eaves forming pediments filled with double-hung sash and shaped shingles, two tall brick chimneys, concrete-masked stone foundation. Photo 1 from north viewed (front gabled ell left, dormer right, stone walls, chimney).

## Match decision

Chosen 2eb5742e point-in-footprint (true dist 0.0m recomputed), area 92.1m2; nearest other 26m2 outbuilding 12.5m SE rejected. Front modelled north (+v) per photo caption. Original score/distM not trusted (offset bug).
Chosen GERS `2eb5742e-bb2a-4507-b216-42fe3b4c8fd2` v2, true dist 0.0 m, area 92.1 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.951414217, 43.720316967), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×10.2 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 3.9 m / total 7.0 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.52, 0.5, 0.48, 1], roof [0.38, 0.33, 0.29, 1], accent [0.8, 0.78, 0.72, 1], texture stone.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

## Judge reviews

# Judge — 82000387 Scott, Josiah, House (jefferson, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Openings are sparse/irregular and tuff two-tone quoins/pediment shingles are simplified
footprintProblem: none

Photo: 1.5-story tuff house, steep hipped central block, gabled front/west ells, dormers, two brick chimneys. Model (92.1 m2, point-in) captures massing, dormers and chimneys recognizably.
