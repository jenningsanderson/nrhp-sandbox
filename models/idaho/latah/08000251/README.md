---
nrhp_ref: 08000251
name: Soncarty, Edward and Ida, Barn
state: idaho
county: latah
city: Potlatch
address: 1671 Deep Creek Rd.
gers_id: 8f1eba15-7774-40a4-b807-a7abe7dc3926
overture_version: 4
status: finished
held_reason: null
lon: -116.8868853857143
lat: 47.028852642857146
eave_height_m: 3.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000251
sculpt: sculpt.py
anchor:
  lon: -116.8868853857143
  lat: 47.028852642857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000e0f0643c2385dc09f1ad423b28347408a9a43adc4385dc02ea7a90ab2834740dd81959ec4385dc0bef73768af834740e492f47ac1385dc06b27ef88af834740f0cae48ac1385dc0f274536fb2834740378eb344c2385dc0b7b8c667b28347400e0f0643c2385dc09f1ad423b2834740
  bbox:
  - -116.8870042
  - 47.0287905
  - -116.8868091
  - 47.0288829
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.3
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000251 — Soncarty, Edward and Ida, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

30x48ft board-and-batten barn facing east, painted red white trim, east facade four square lower windows, siding break at second-story floor, large hayloft door centered between two small rectangular windows with vertical mullions, triangular hay hood, Gothic-arch roof flaring slightly at gable ends with returns, asphalt shingles over shakes, south vertical plank sliding door centered between entry doors at each end, cupola centered ridgeline louvered all sides end-gabled roof, west four small square lower windows and two rectangular openings above, north horse shelter shed roof on poles along 80 percent of length. Photo 1 of 7 view west.

## Match decision

top candidate score37.1 dist2.9m area132.4m2 matches documented 30x48ft=133.7m2 almost exactly. Chosen 8f1eba15-7774-40a4-b807-a7abe7dc3926 v4 score 37.1, dist 2.9 m,
area 132.4 m2. Anchor = footprint ring vertex-mean (-116.8868853857143, 47.028852642857146),
never the NRHP point (-116.88692636099995, 47.02876540900007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 8.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.62, 0.22, 0.16, 1], roof [0.48, 0.45, 0.42, 1], accent [0.94, 0.94, 0.92, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4.5/4/4/4.5/4.5 = 4.30
Verdict: PASS
Largest discrepancy: West gable upper openings missing; hay hood reads as flat slab
footprintProblem: none
