---
nrhp_ref: '95001418'
name: Hobart Rock Island Depot
state: oklahoma
county: kiowa
city: Hobart
address: 518 S. Main
gers_id: 71c160dd-b390-40f8-948f-5315f063dd0f
overture_version: 4
status: finished
held_reason: null
lon: -99.0925909
lat: 35.02281045
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001418
sculpt: sculpt.py
anchor:
  lon: -99.0925909
  lat: 35.02281045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000e749e361ebc558c05a8a3fe5f38241401eba4505f3c558c05fbd40fff382414072b8a008f3c558c0adf5ea88e882414008f47810f1c558c0ca6aba9ee8824140d94a9ea1eec558c035ed629ae9824140ec7310cfedc558c009afb893e3824140f6f5d786e5c558c05aa1a3b0e6824140905bddfbe5c558c02f4498ece982414015809076edc558c0e3b2c00de7824140f7ab00dfedc558c0478666e8e9824140db11f351ebc558c06a42a4f0ea824140ab764d48ebc558c004e78c28ed8241406fb1ec93edc558c00a1a8e42ed824140b6bc72bdedc558c0099e8c3bef8241406ae3e36eebc558c01a097e65ef824140e749e361ebc558c05a8a3fe5f3824140
  bbox:
  - -99.0929586
  - 35.0225701
  - -99.0921342
  - 35.0230712
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 95001418 — Hobart Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1909 Prairie School depot, one story, 146 ft E-W x 26.5-34 ft N-S, brick veneer to 6 ft capped wood/copper moulding, stucco above, double-hipped brown shingle roof higher over central waiting rooms, wide overhang exposed rafter tails, short square copper-detailed towers breaking eave at centre N+S, half-hexagonal awning over south ticket bay, 4/1 windows, recessed doors sidelights/transoms, single brick chimney; photo viewed.

## Match decision

Chosen GERS `71c160dd-b390-40f8-948f-5315f063dd0f` v4, score 37.5, dist 2.5 m,
area 1983.1 m², sources OpenStreetMap, Microsoft ML Buildings.
score 37.5 dist 2.5 but footprint 1983 m2/75x55 m is MERGED depot+platform+adjacent; modelled documented 44.5x9.5 m depot strip within it; identity_held merged.
Anchor = footprint ring vertex-mean (-99.09259090, 35.02281045), never the NRHP point
(-99.09232044999999, 35.022606547000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44.5×9.5 m block (centre offset 0.0,-5.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95001418 Hobart Rock Island Depot
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: centre north/south towers are modelled full-height to the eave instead of short square towers breaking the eave, and the half-hexagonal ticket-bay awning is a rectangular slab.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long 146 ft one-storey mass with higher central double-hipped roof, lower end hips, wide overhang/brackets, brick veneer base to ~6 ft with moulding band, stucco above, regular windows, recessed paired doors, towers and single chimney all read against nomination and photo. Footprint is merged depot/platform/adjacent, but the documented depot strip is modelled at documented size within it.
Regression/detail check: Window/door rhythm regular; tower/awning silhouette simplified, chimney rises above stated total height, HOBART signage absent.
