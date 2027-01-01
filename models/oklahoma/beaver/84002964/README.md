---
nrhp_ref: '84002964'
name: Beaver County Courthouse
state: oklahoma
county: beaver
city: Beaver City
address: Off US 270
gers_id: 75d4eb24-c2a9-4272-bbfe-2db46f317fca
overture_version: 2
status: finished
held_reason: null
lon: -100.52163264
lat: 36.81591352
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002964
sculpt: sculpt.py
anchor:
  lon: -100.52163264
  lat: 36.81591352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000001b51908e612159c0604a13a573684240561eee34632159c0ee04fbaf73684240155d7237632159c0d780adb772684240d9e2642c642159c07e7d63be726842406da23b2d642159c007a92567726842404f8358ec652159c02b23e47272684240d82148ef652159c0676fdf59716842409cd54c08672159c0a22b6c61716842405a14d10a672159c08ba71e69706842406c825e6e662159c0a3e9ec64706842409c1d0478662159c05111a7936c6842405663096b632159c0f2da5b806c684240d3e01170632159c0a65df1796a6842400abb287a602159c04727a6666a684240b7bccd76602159c0ab0084b46b684240f9c500e45f2159c0580229b16b684240cf4653e25f2159c0e06f6a566c6842402e217aad5f2159c0b7f0bc546c68424052842fa75f2159c02ca51ded6e684240827e95325f2159c0d9a6c2e96e684240f9dfa52f5f2159c06d043d2f70684240342669a35f2159c02c43c1317068424058891e9d5f2159c0bf3edfbb726842402ebf1df2602159c090ba42c4726842402ebf1df2602159c04ecbb4a272684240da8f1491612159c03689e6a6726842401b51908e612159c0604a13a573684240
  bbox:
  - -100.5219142
  - 36.8157471
  - -100.5214347
  - 36.8160305
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002964 — Beaver County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926 two-story square red brick courthouse, 75 ft square, nine bays each elevation, flat roof, triple-hung single-light windows, three rounded-arch windows above south entrance, stone sills/fascia painted white, east entrance recessed rounded arch, south entrance flat porch, metal/glass doors twin sidelights, 5 ft yellow-brick water table, bricked basement windows, continuous stone sill molding; photo viewed.

## Match decision

Chosen GERS `75d4eb24-c2a9-4272-bbfe-2db46f317fca` v2, score 115.0, dist 0.0 m,
area 922.8 m², sources OpenStreetMap, Microsoft ML Buildings, name Beaver County Courthouse.
score 115 point-in-footprint+exact name, area 922.8 bbox 42.7x31.3 includes west annex/appendages; modelled 75 ft square main block + lower west annex; identity confident, footprint complex.
Anchor = footprint ring vertex-mean (-100.52163264, 36.81591352), never the NRHP point
(-100.52152850299996, 36.815957078000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×22.9 m block (centre offset 5.0,-4.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: nine bays coded on each elevation with basement windows; east recessed rounded-arch entrance with sidelights added; west annex reduced, lowered and windowed; south porch made flat/recessed without columns; main block refitted to footprint centre.

Heights eave 9.2 m / total 10.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84002964 Beaver County Courthouse
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: blank west annex is oversized/dominant and non-south elevations have six bays rather than the documented nine bays on each elevation; east recessed rounded-arch entrance is absent.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 75 ft square two-storey red-brick main block, flat roof/parapet, white stone fascia bands, yellow-brick water table, triple-hung-style windows, three arched windows over the south entrance and flat south porch match nomination/photo. South porch columns overstate the recessed/flat porch, basement bricked windows and east arch/sidelights are missing, and the complex footprint's west annex is modelled as a blank slab.
Regression/detail check: South window rhythm regular and arches correct; annex blankness and missing east arch are silhouette/detail regressions, no dormers/spire/signage.
