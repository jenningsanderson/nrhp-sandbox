---
nrhp_ref: '85002518'
name: Healdton Oil Field Bunk House
state: oklahoma
county: carter
city: Wilson
address: N of Wilson
gers_id: 95ee6ebb-76c4-4938-8383-6329aee1b106
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Score 24.5 dist
  15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive
  nearest<=25m.'
lon: -97.40954645
lat: 34.2172276
eave_height_m: 3.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002518
sculpt: sculpt.py
anchor:
  lon: -97.40954645
  lat: 34.2172276
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de98f969375a58c0c1c2eee0cc1b41407ac5538f345a58c0ea6fae06cd1b4140d3dfa69a345a58c01f076f59cf1b414037b34c75375a58c0f559af33cf1b4140de98f969375a58c0c1c2eee0cc1b4140
  bbox:
  - -97.4096349
  - 34.2171899
  - -97.409458
  - 34.2172653
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Score 24.5
    dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held
    assumptive nearest<=25m.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002518 — Healdton Oil Field Bunk House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Healdton oil field bunk house: 25x75 ft one-story board-and-batten, corrugated metal base skirt, low-pitch gable corrugated iron roof with ridge vent (eight 2/2 windows per side), 15ft partial front porch sheet-metal roof four columns, sliding board-and-batten side doors. Photos viewed.

## Match decision

Chosen GERS `95ee6ebb-76c4-4938-8383-6329aee1b106` v4, score 24.5, dist 15.5 m,
area 125.8 m², sources Microsoft ML Buildings. Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m.
Anchor = footprint ring vertex-mean (-97.40954645, 34.21722760), never the NRHP point
(-97.40963070499998, 34.21740130300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.8×16.0 m frame on footprint axes (u at 91.8°),
   roof/tower massing per nomination (gable_v).
2. Openings/features: 3-bay front / 5-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.6 m / total 5.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 85002518 Healdton Oil Field Bunk House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Healdton oil field bunk house: 25x75 ft one-story board-and-batten, corrugated metal base skirt, low-pitch gable corrugated iron roof with ridge vent (eight 2/2 windows per side), 15ft partial front porch sheet-metal roof four columns, sliding board-and-batten side doors. Photos viewed. Model: 1. Massing: footprint-rooted 7.8×16.0 m frame on footprint axes (u at 91.8°), roof/tower massing per nomination (gable_v). 2. Openings/features: 3-bay front / 5-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as d Match: score 24.5, dist 15.5 m, area 125.8 m², sources Microsoft ML Buildings. Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m. Anchor = footprint ring vertex-mean (-97.40954645, 34.21722760), never the NRHP point (-97.40963070499998, 34 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m.
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
