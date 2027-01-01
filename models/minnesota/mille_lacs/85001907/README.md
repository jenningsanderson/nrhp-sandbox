---
nrhp_ref: '85001907'
name: Gile, Ephraim C., House
state: minnesota
county: mille_lacs
city: Princeton
address: 311 8th Ave., S.
gers_id: 14206b14-e77f-453a-8a75-bd45f173d7ee
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 10.1m'
lon: -93.58512081
lat: 45.56596127
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001907
sculpt: sculpt.py
anchor:
  lon: -93.58512081
  lat: 45.56596127
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000013995e07736557c032aa0ce36ec846405591c0d5706557c0d978b0c56ec8464073c174b5706557c054e4107173c846407e946cd0726557c01856968d73c84640eff08dd7726557c0a29bfd8172c846400070ecd9736557c0ef94698f72c84640ee4916e6736557c0b4b002d770c84640c59ff2f9726557c0fc766dca70c8464013995e07736557c032aa0ce36ec84640
  bbox:
  - -93.5851989
  - 45.5658805
  - -93.5850042
  - 45.5660264
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 10.1m'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001907 — Gile, Ephraim C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1872 1.5-story Gothic Revival brick house, L-plan, squared-columned porch width of front inside el (enclosed ca.1965), moderately sloped asphalt roof, two narrow street dormers, 6/6 sash throughout, scrollwork beneath eaves, heavy Gothic window cornice mouldings/finials, rear summer-kitchen wing extended to garage 1950s. Photo looking northwest viewed: front gable wing + side wing dormers.

## Match decision

Chosen GERS `14206b14-e77f-453a-8a75-bd45f173d7ee` v4, score 29.9, dist 10.1 m,
area 189.8 m², sources ['Microsoft ML Buildings']. Nearest 14206b14 score29.9 dist10.1m area189.8m2 L-shaped bbox15.2x16.1m assumptive <=25m identity_held; L form converges with nomination.
Anchor = footprint ring vertex-mean (-93.58512081, 45.56596127), never the NRHP point [-93.58521054299996, 45.565805803000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×16.1 m extent on footprint axes (u at 0.0°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 4.7 m / total 7.6 m from nomination form and photo
proportion. Wall [0.55, 0.32, 0.25, 1], roof [0.32, 0.3, 0.3, 1], accent [0.88, 0.86, 0.8, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 85001907

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: street dormers, enclosed porch inside the el, and Gothic scrollwork/finials do not read in the render; openings are sparse
footprintProblem: none

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

L-plan 1.5-storey brick massing with intersecting gables, finial and chimney converges with the nomination and L-shaped footprint. However the two narrow street dormers, squared-column porch, 6/6 sash rhythm, heavy Gothic window cornices and eave scrollwork are weak/absent from the judged view. Regression/detail: few windows but regular, finial is correctly a finial not a spire, dormer placement/orientation must be verified against photo before adding complexity.
