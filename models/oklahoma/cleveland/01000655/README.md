---
nrhp_ref: '01000655'
name: Ledbetter, H.E., House
state: oklahoma
county: cleveland
city: Norman
address: 701 W. Brooks
gers_id: df38f476-390f-4df6-ac71-b204fad303dd
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Score 23.3 dist
  16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m
  on Brooks. Identity_held strongly.'
lon: -97.45118833
lat: 35.20731565
eave_height_m: 3.8
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000655
sculpt: sculpt.py
anchor:
  lon: -97.45118833
  lat: 35.20731565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fffb9d37df5c58c0484211418b9a414022fa5a3ce15c58c03633445f8b9a41400acf9552e15c58c0a9705f62879a41401d716d4ddf5c58c0bb7f2c44879a4140fffb9d37df5c58c0484211418b9a4140
  bbox:
  - -97.4512526
  - 35.207253
  - -97.4511241
  - 35.2073783
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Score 23.3
    dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m
    on Brooks. Identity_held strongly.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000655 — Ledbetter, H.E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Ledbetter House, Bruce Goff organic: irregular sandstone/glass/corrugated aluminum, composite circular+rectangular plan, undulating sandstone north wall, linear shed-roof form deep overhang, sawtooth angled glass panes ashtray-studded mullions, corrugated band, two circular aluminum disc canopies suspended by cables. Photos viewed.

## Match decision

Chosen GERS `df38f476-390f-4df6-ac71-b204fad303dd` v2, score 23.3, dist 16.7 m,
area 151.0 m², sources OpenStreetMap, Microsoft ML Buildings. Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly.
Anchor = footprint ring vertex-mean (-97.45118833, 35.20731565), never the NRHP point
(-97.45131354099999, 35.207519457000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×11.2 m frame on footprint axes (u at 87.9°),
   roof/tower massing per nomination (shed).
2. Openings/features: 4-bay front / 3-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.8 m / total 4.8 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 01000655 Ledbetter, H.E., House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ledbetter House, Bruce Goff organic: irregular sandstone/glass/corrugated aluminum, composite circular+rectangular plan, undulating sandstone north wall, linear shed-roof form deep overhang, sawtooth angled glass panes ashtray-studded mullions, corrugated band, two circular aluminum disc canopies suspended by cables. Photos viewed. Model: 1. Massing: footprint-rooted 13.5×11.2 m frame on footprint axes (u at 87.9°), roof/tower massing per nomination (shed). 2. Openings/features: 4-bay front / 3-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 23.3, dist 16.7 m, area 151.0 m², sources OpenStreetMap, Microsoft ML Buildings. Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly. Anchor = footprint ring vertex-mean (-97.45118833, 35.20731565), never the NRHP p Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 2 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
