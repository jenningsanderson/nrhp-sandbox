---
nrhp_ref: 16000144
name: Centennial Hall
state: new-hampshire
county: rockingham
city: North Hampton
address: 105 Post Rd.
gers_id: 08609d8b-db71-4346-975f-8ee2bbdcc2db
overture_version: 2
status: finished
lon: -70.84582955
lat: 42.9785284
eave_height_m: 8.6
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000144
sculpt: sculpt.py
anchor:
  lon: -70.84582955
  lat: 42.9785284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005b7d755520b651c0d826bad3427d4540ff08c38025b651c0a9609edf417d4540ff95952625b651c040ea65ca3d7d4540e360808e20b651c0d4bda9a33e7d4540e9aa8aba20b651c07a3e5ea3407d45402bb4bd2720b651c0143136be407d45405b7d755520b651c0d826bad3427d4540
  bbox:
  - -70.846039
  - 42.9784482
  - -70.8457126
  - 42.9786019
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 16000144 — Centennial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1876 Stick/Second Empire, 45x75ft, 2-story clapboard, granite front/brick foundation, slate straight mansard, front tower breaking front slope triangular window, square open cupola replica copper pyramidal roof weathervane 1876, west 3-bay facade center entrance porch slate hip decorative truss double doors 5-light transom, pair narrow 4/4 above, 6/6 sash, side elevations 7 upper windows, first-floor bands (south 1+5+3+door, north 11), 2 gabled dormers each roof slope 3/3, tall brick chimney north slope, rear 3-bay + 1-story hip bathroom addition 1918. Photos in Text PDF viewed (Photos PDF placeholder): tan clapboard, gray slate mansard, cupola.

## Match decision

confident: top score115.0 dist0.0 area335.9 point-in-footprint, 14.2x23m in frame vs 45x75ft + rear addition. Chosen GERS `08609d8b-db71-4346-975f-8ee2bbdcc2db` v2, score 115.0, dist 0.0 m,
area 335.9 m². Anchor = footprint ring vertex-mean (-70.8458296, 42.9785284),
never the NRHP point (-70.84601518299996, 42.978485325000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -82°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: plain hip replaced by straight slate mansard (steep lower slope to break cornice at 11.3 m + shallow upper cap); gabled dormers set into mansard slopes (sides + front); front tower raised through front slope with arched/triangular window suggestion, open cupola re-seated on tower pyramid.

Heights eave 8.6 m / total 15.5 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 16000144 Centennial Hall
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 2/4/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Straight slate mansard modelled as plain hip roof; rebuild steep mansard slopes with dormers in slope and tower breaking front slope.
footprintProblem: none
45x75ft 2-story block, front tower/cupola and rear addition placed correctly, but defining Second Empire mansard silhouette is wrong.
West 3-bay facade, paired narrow windows, 7 upper side windows and regular lower rhythm match well.
Tan clapboard/grey slate palette and porch/chimney present; cupola reads detached in render.
Confident point-in-footprint match, dimensions fit 335.9 m2 footprint.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Mansard upper cap reads as a flat slab and cupola/tower junction is still detached-looking; triangular tower window is only suggested by an arch.
footprintProblem: none
Improvement vs prior 3.40: straight mansard with break cornice replaces plain hip, dormers sit in the slopes, and tower breaks the front slope; regular side/facade bays retained.
Minor regression vs stage 3: dormers are smaller/less legible in render, but placement is more correct; no unevidenced complexity added.
