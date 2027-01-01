---
nrhp_ref: '82002988'
name: Winsted City Hall
state: minnesota
county: mcleod
city: Winsted
address: 181 1st St., N.
gers_id: 37f9061b-1e70-4af2-adf6-4fa3098afc06
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged footprint'
lon: -94.04637291
lat: 44.96547825
eave_height_m: 8.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002988
sculpt: sculpt.py
anchor:
  lon: -94.04637291
  lat: 44.96547825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000b560f3bbfa8257c06622b605957b4640ce07baacf88257c0dd9acf14957b4640ce07baacf88257c08ab6195d947b46405d4cd823f98257c090bb0853947b4640b04a3327f98257c06770a5e8927b4640ec6580b0f88257c0eaf29ce3927b46405dab98a5f88257c0b7bd384c8f7b4640c423f1f2f48257c0c3f5285c8f7b464000e07dfaf48257c0eaf29ce3927b4640003f3e7cf48257c0eaf29ce3927b464059599187f48257c019710168947b464000e07dfaf48257c09cf3f862947b46403b9c0a02f58257c029fe94cf977b464022ef0b9ef88257c029fe94cf977b46400491459af88257c0590c6833987b46406928a4ebf88257c0590c6833987b464044a8ad6cfa8257c0590c6833987b464098022db8fa8257c0590c6833987b4640b560f3bbfa8257c06622b605957b4640
  bbox:
  - -94.0465536
  - 44.9653106
  - -94.0461722
  - 44.9655823
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged footprint'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002988 — Winsted City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895 two-story orange-brick simplified Queen Anne city hall, rectangular, longitudinal axis parallel N 1st St (east principal facade), semicircular/segmental arched windows, recessed 2nd-story bays with pilasters, corbelled cornices, two square corner towers pyramidal roofs flanking central pediment name/date plaque, left (north) tower open belfry with fire bell, high granite foundation rear. Photo looking southwest viewed.

## Match decision

Chosen GERS `37f9061b-1e70-4af2-adf6-4fa3098afc06` v2, score 48.8, dist 16.2 m,
area 639.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named candidate 37f9061b 'Winsted City Hall' score48.8 dist16.2m area639.9m2, margin16.2 over unnamed south neighbour; footprint is merged/complex (west wing), model east main block only, identity_held for merged extent.
Anchor = footprint ring vertex-mean (-94.04637291, 44.96547825), never the NRHP point [-94.04633741099997, 44.965165898000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×30.0 m extent on footprint axes (u at 0.0°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 8.2 m / total 12.6 m from nomination form and photo
proportion. Wall [0.62, 0.34, 0.22, 1], roof [0.3, 0.28, 0.3, 1], accent [0.22, 0.25, 0.3, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82002988

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: merged 639.9 m2 footprint is larger than the modelled east main block; west wing/additions are omitted
footprintProblem: too-big

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Two-storey rectangular block, arched regular openings, pilasters, corbelled bands, central pediment/plaque and two pyramidal corner towers (north belfry opening) match the photo in outline. Orange-brick identity is washed out in render, recessed bays and granite foundation are weak, and tower/belfry detail is minimal. Regression/detail: arched windows regular, CITY HALL plaque present without lettering, no spurious spire; belfry bell/opening needs strengthening.
