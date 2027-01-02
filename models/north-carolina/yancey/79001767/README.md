---
nrhp_ref: '79001767'
name: Yancey County Courthouse
state: north-carolina
county: yancey
city: Burnsville
address: W. Main at Town Square
gers_id: 5149a800-be3d-46d1-b036-7c2e50bcce70
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held reassigned to Burnsville Town Hall footprint
  score 15.2 on name/address/size convergence
lon: -82.30052952916667
lat: 35.91699343333333
eave_height_m: 7.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001767
  substitute_text: https://en.wikipedia.org/wiki/Yancey_County_Courthouse
sculpt: sculpt.py
anchor:
  lon: -82.30052952916667
  lat: 35.91699343333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000000cb501333a9354c0fdef2d5162f54140e26366553a9354c009ccf91862f5414070b6b9313d9354c07a6d365662f541407500c45d3d9354c05c829dac62f541408194d8b53d9354c0eb3c85b762f54140107dd2e43d9354c0f7ea3e5b62f54140a553b2f73d9354c0aa398abd61f54140166bb8c83d9354c0c21f347161f54140ab4198db3d9354c07c4b94185ff54140ce00721d3e9354c0a03b1cb85ef54140ce00721d3e9354c0598f56105ef541401cb5c2f43d9354c0eef208c95df541409fad83833d9354c0e8bf07af5df541402202695a3d9354c0d0d95dfb5df54140f4e560913a9354c0717500c45df54140773a46683a9354c07d23ba675df541402aceac003a9354c000a6b1625df54140bf4868cb399354c0e8bf07af5df54140e2ab1dc5399354c041a9ac5c5ef541402aceac003a9354c029c302a95ef541400c59ddea399354c0e00acd1a61f54140fad6e2ae399354c0ce29125d61f541401e3a98a8399354c0a462adeb61f541400021edda399354c0fdef2d5162f541400cb501333a9354c0fdef2d5162f54140
  bbox:
  - -82.3006662
  - 35.9169124
  - -82.3003942
  - 35.9170751
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity_held reassigned to Burnsville Town Hall footprint
    score 15.2 on name/address/size convergence
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001767 — Yancey County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://en.wikipedia.org/wiki/Yancey_County_Courthouse); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

1908 two-story Classical Revival stuccoed concrete-block old courthouse, now Burnsville Town Hall at 2 Town Square, SW corner of square; central pedimented entrance pavilion on north side surmounted by blocky cupola (original cupola moved to 1965 courthouse, later clock tower here), Corinthian pilasters, polygonal corner projections (visible in footprint corners). Replica relationship: Mitchell courthouse nomination calls Mitchell a replica of Yancey being built same time. Front = north (+v).

## Match decision

Chosen GERS `5149a800-be3d-46d1-b036-7c2e50bcce70` v1, score 15.2, dist 24.8 m,
area 339.6 m², candidate name 'Burnsville Town Hall', sources OpenStreetMap.
CHOSEN candidate idx5 'Burnsville Town Hall' score 15.2, dist 24.8m, area 339.6m2 by name/address/size convergence: old courthouse IS Town Hall. REJECTED top tiny candidates Book Cellar 81.3m2/4.9m and unnamed 89.1m2/7.5m (too small, wrong identity), Citizens Bank footprint 204.2m2 (90000545), District Attorney/Town Center etc. REJECTED named 'Yancey County Courthouse' 1396.0m2 east of Chase-Coletta: that is the 1965 present courthouse, not 1908. identity_held: score<34, chosen on documented current-name identity; dist 24.8m is NRHP point offset.
Anchor = footprint ring vertex-mean (-82.30052952916667, 35.91699343333333), never the NRHP point
([-82.30012892499997, 35.916903052000066]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×18.0 m frame (u at 0°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.

Eave 7.8m, hip ridge 9.4m, cupola/clock tower top 13.2m inferred from documented two stories + blocky cupola; Overture height 21.0 implausible, not used. Palette WALL=[0.88, 0.85, 0.78, 1] ROOF=[0.38, 0.4, 0.42, 1] ACCENT=[0.22, 0.24, 0.27, 1],
texture ashlar. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 79001767 (independent judge J3)

Scores: 3/3/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: full 24.5x18.0 m rectangle (441 m2) fills a 339.6 m2 polygonal-corner footprint, and the hip roof is a near-flat slab (7.8->9.4 m) under a small blocky cupola
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: two-story Classical Revival block, central north pedimented pavilion and cupola present, but pavilion projects beyond the footprint, roof pitch is far too shallow to read as the documented courthouse roof, and corner cylinders sit inside filled rectangle corners rather than forming the polygonal projections. Openings: uniform 7-bay x 2-story grid on long sides and 5-bay ends is invented regularity; pavilion windows overlap the central bays. Features: Corinthian pilasters, cornice/base bands, cupola arch present in simplified form. Materials: stuccoed concrete-block cream is plausible, ashlar texture overstates rustication. Footprint: identity reasoning (Town Hall, rejecting 1965 courthouse and tiny candidates) is sound, but geometry overshoots the polygon by ~30% in plan area.

## Regression / detail check

Regression/detail: openings regular to a fault — no bay hierarchy at the pavilion; silhouette: cupola is a blocky tower (correct type, not a spire), pediment pyramid simplified, no signage/date. No complexity-without-evidence beyond the uniform grid.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.
