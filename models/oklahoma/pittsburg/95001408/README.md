---
nrhp_ref: '95001408'
name: Aldridge Hotel
state: oklahoma
county: pittsburg
city: McAlester
address: 200 E. Carl Albert Pkwy.
gers_id: c7fc07bb-0c6a-4911-af81-62946c81d1d0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.7667973
lat: 34.9322616
eave_height_m: 34.0
total_height_m: 37.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001408
sculpt: sculpt.py
anchor:
  lon: -95.7667973
  lat: 34.9322616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006c521be615f157c0e37ed12f5b7741407de5e6c017f157c0e289c5145177414033c2db8310f157c02cd269824d774140222f10a90ef157c02cc7759d577741406c521be615f157c0e37ed12f5b774140
  bbox:
  - -95.7670748
  - 34.9320529
  - -95.7665198
  - 34.9324703
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001408 — Aldridge Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Aldridge Hotel 1929-30: eleven-story rectangular brick-veneered concrete, approx 135x150ft, small penthouse, one-story base, Sullivanesque, polychromatic red/dark-grey brick with white cast stone, regular window grid, HOTEL ALDRIDGE rooftop sign (photo, lettering not modelled as text), built-up concrete roof.

## Match decision

Chosen GERS `c7fc07bb-0c6a-4911-af81-62946c81d1d0` v3, score 106.7, dist 0.0 m,
area 1499.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 106.7 point-in-footprint name-sim 0.67 'Aldridge Apartments' area 1499 vs nomination ~1880m2 (truncated); Overture height 21.9m below 11-story form, nomination storeys govern.
Anchor = footprint ring vertex-mean (-95.76679730, 34.93226160), never the NRHP point [-95.76681536699994, 34.932278730000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.11,21.11] v[-17.81,17.81] m on footprint axes
   (u at -16.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; penthouse/rooftop mass and rooftop sign band. Addresses judge's largest discrepancy ("eleven-story mass present but window grid sparse/offset and penthouse/rooftop sign weak in render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 34.0 m / total 37.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 95001408 Aldridge Hotel
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: eleven-story mass present but window grid sparse/offset and penthouse/rooftop sign weak in render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Aldridge Hotel 1929-30: eleven-story rectangular brick-veneered concrete, approx 135x150ft, small penthouse, one-story base, Sullivanesque, polychromatic red/dark-grey brick with white cast stone, regular window grid, HOTEL ALDRIDGE rooftop sign (photo, lettering not modelled as text), built-up concrete roof. Model: 1. Massing: footprint-rooted rect u[-21.11,21.11] v[-17.81,17.81] m on footprint axes (u at -16.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 106.7, dist 0.0 m, area 1499.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 106.7 point-in-footprint name-sim 0.67 'Aldridge Apartments' area 1499 vs nomination ~1880m2 (truncated); Overture height 21.9m below 11-story form, nomination storeys govern. Anchor = footprint ring  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: eleven-story mass present but window grid sparse/offset and penthouse/rooftop sign weak in render
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; penthouse/rooftop mass and rooftop sign band. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
