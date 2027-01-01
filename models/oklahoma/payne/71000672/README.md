---
nrhp_ref: '71000672'
name: Old Central, Oklahoma State University
state: oklahoma
county: payne
city: Stillwater
address: Oklahoma State University campus
gers_id: c38904a5-9f4a-42fd-97bb-1ede104e0d18
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held score<34, name/size convergence
lon: -97.06658826
lat: 36.12081793
eave_height_m: 9.2
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000672.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000672.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000672
sculpt: sculpt.py
anchor:
  lon: -97.06658826
  lat: 36.12081793
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000025bec925444458c0c802cbb6780f4240ef1a99ec444458c0b6c5ebb0780f4240fb3b80ea444458c0c3efa65b760f4240ddafa7c2444458c0ed6e545d760f424089b14cbf444458c0722bce62730f424014701981424458c07d63be72730f42404910ae80424458c0830651ad740f4240f72e9402414458c02f08f6a9740f42405c53c5f9404458c05290e91a770f42406286c613414458c0220c4d23770f42408b057415414458c0b0c0fcba780f4240a213f879424458c0b0c0fcba780f424043f4b578424458c02d8084bc790f4240b97da026444458c0da8129b9790f424025bec925444458c0c802cbb6780f4240
  bbox:
  - -97.0667068
  - 36.1207088
  - -97.0664658
  - 36.1209026
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held score<34, name/size convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000672 — Old Central, Oklahoma State University

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held score<34, name/size convergence. No judge scores claimed; awaiting independent judge.

## Evidence

Old Central OSU pressed red brick and native sandstone, approx 67ft square, gabled roof topped by belfry and bell, ventilation tower and two chimneys, stone stairway NW corner, main south entrance with sub-ground basement stair, original window/door openings. Text and Photos PDF read/viewed (sheet).

## Match decision

Chosen GERS `c38904a5-9f4a-42fd-97bb-1ede104e0d18` v2, score 28.2, dist 11.8 m,
area 370.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named 'Old Central' candidate score28.2 dist11.8m area370.2 bbox22x21m = 67ft square; name+size convergence, identity_held (score<34).
Anchor = footprint ring vertex-mean (-97.06658826, 36.12081793), never the NRHP point
(-97.06670683199997, 36.12060218200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5×22.3 m block on footprint axes
   (u at 175.4°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 9.2 m / total 13.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("identity/footprint held: score<34, name/size convergence") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 71000672 Old Central, Oklahoma State University
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34, name/size convergence
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Old Central OSU pressed red brick and native sandstone, approx 67ft square, gabled roof topped by belfry and bell, ventilation tower and two chimneys, stone stairway NW corner, main south entrance with sub-ground basement stair, original window/door openings. Text and Photos PDF read/viewed (sheet). Model: 1. Massing: footprint-rooted 22.5×22.3 m block on footprint axes (u at 175.4°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 28.2, dist 11.8 m, area 370.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named 'Old Central' candidate score28.2 dist11.8m area370.2 bbox22x21m = 67ft square; name+size convergence, identity_held (score<34). Anchor = footprint ring vertex-mean (-97.06658826, 36.12081793), never t Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34, name/size convergence
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Old Central OSU pressed red brick and native sandstone, approx 67ft square, gabled roof topped by belfry and bell, ventilation tower and two chimneys, stone stairway NW corner, main south entrance with sub-ground basement stair, original window/door openings. Text and Photos PDF read/viewed (sheet). Old Central OSU Stage-5 fix components: tower (evidence-supported: tower; unsupported/generic: none); triangles 1040->1080, bbox [25.1, 18.4, 25.1]->[25.1, 18.4, 25.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
