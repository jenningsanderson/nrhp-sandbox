---
nrhp_ref: '84003154'
name: Marshall County Courthouse
state: oklahoma
county: marshall
city: Madill
address: Courthouse Sq.
gers_id: 9d1885db-64b9-44c2-bbba-eef5f7a898a8
overture_version: 2
status: finished
held_reason: null
lon: -96.77063838
lat: 34.0907777
eave_height_m: 12.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003154
sculpt: sculpt.py
anchor:
  lon: -96.77063838
  lat: 34.0907777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa9d81ec503158c0e82bed79a30b41405df8c1f9543158c0cba8e8fea00b41405ee7f05a533158c0db8827bb990b4140312d454d4f3158c0f80b2c369c0b4140fa9d81ec503158c0e82bed79a30b4140
  bbox:
  - -96.7708115
  - 34.090629
  - -96.7704652
  - 34.0909264
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 84003154 — Marshall County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1914 Marshall County Courthouse: large 3-story approximately square faced-stone-block building, all four sides identical, central portion of each side slightly recessed with five window bays separated by Ionic columns rising above first floor to frieze, modern metal windows, large corner pilasters, centered recessed doorways each side, projecting cornice surmounted by parapet, flat roof. Photo: west front, pale stone, regular bays, flagpole.

## Match decision

Chosen GERS `9d1885db-64b9-44c2-bbba-eef5f7a898a8` v2, score 90.0, dist 0.0 m,
area 635.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint area 635.2m2; footprint 24.9x26.8m square-ish matches text.
Anchor = footprint ring vertex-mean (-96.77063838, 34.09077770), never the NRHP point
(-96.77061038099998, 34.09086855400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.45,12.45] v[-13.4,13.4] m, u at 21.8°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 12.0 m / total 13.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — marshall/84003154 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: slightly recessed central portion of each side not modelled; Ionic capitals simplified to plain shafts
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Three-story square pale-stone courthouse, flat roof, projecting cornice/parapet, five bays per side separated by columns above first floor, corner pilasters and centred recessed doorways on all four sides match text/photo and footprint. Regression/detail: bay rhythm exemplary and regular; flagpole omitted, no silhouette inventions.
