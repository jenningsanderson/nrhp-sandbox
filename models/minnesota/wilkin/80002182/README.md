---
nrhp_ref: '80002182'
name: Wilkin County Courthouse
state: minnesota
county: wilkin
city: Breckenridge
address: 316 S. 5th
gers_id: f2ca6e5a-0212-41dc-be09-e5547965d50f
overture_version: 1
status: finished
held_reason: null
lon: -96.58718172
lat: 46.26044058
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002182
sculpt: sculpt.py
anchor:
  lon: -96.58718172
  lat: 46.26044058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004ffd288f932558c03d409c2c5a214740ac21cc48982558c0840607205a21474094c8f43a982558c00c512a865021474098fa7953912558c06c877599502147405c55f65d912558c09202b0a657214740329f628b932558c080c5d0a0572147404ffd288f932558c03d409c2c5a214740
  bbox:
  - -96.5874197
  - 46.2602699
  - -96.586995
  - 46.2605644
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002182 — Wilkin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 two-story Beaux Arts/City Beautiful brick courthouse, high raised Bedford-limestone basement (effectively first floor), rectangular plan, flat roof hiding interior central dome (not exterior), west main entrance up broad steps, bronze double doors+transom, stone cornice on pilasters, carved eagle, closely spaced windows separated by raised brick pilasters with stone caps, garlands over corner top windows, polychrome ceramic flowers between floors + floral frieze (photo: 9-bay west front, raised basement).

## Match decision

Chosen GERS `f2ca6e5a-0212-41dc-be09-e5547965d50f` v1, score 115.0, dist 0.0 m,
area 970.4 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Wilkin County Courthouse'"].
Point-in+exact name GERS f2ca6e5a score115 area970m2 bbox32.7x32.6; law-enforcement neighbour rejected. Margin 88.2.
Anchor = footprint ring vertex-mean (-96.58718172, 46.26044058), never the NRHP point [-96.58733952899996, 46.26033755900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.6×32.7 m block on footprint axes (u at 90°, front at +v, centre offset -2.59,1.97), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 11.0 m / total 12.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.25, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — wilkin 80002182 Wilkin County Courthouse

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/4/3/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: raised brick pilasters with stone caps, garlands and polychrome ceramic/floral frieze are absent; eagle is a blank block
footprintProblem: none

Critique: Flat roof correctly hides the interior dome (no exterior dome invented), high limestone basement band, broad entrance steps, bronze-door opening with arched window above, and closely spaced 9-bay front (8+centre) with 6-bay sides match text/photo. Square model fills the footprint notch (rect 1,066 m2 vs 970 m2 footprint) but point-in exact-name match is strong. Regression/detail: window rhythm regular, no statue/spire confusion, signage not invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
