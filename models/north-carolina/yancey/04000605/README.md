---
nrhp_ref: '04000605'
name: Chase--Coletta House
state: north-carolina
county: yancey
city: Burnsville
address: 108 Town Sq.
gers_id: 67991af7-45a8-402a-b314-2afac9cdf9f3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.298864
lat: 35.916620675000004
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000605
  substitute_text: https://files.nc.gov/ncdcr/nr/YC0023.pdf
sculpt: sculpt.py
anchor:
  lon: -82.298864
  lat: 35.916620675000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de33b7e71e9354c0d4ddd0ef56f54140bfb277eb219354c0aae8595a57f54140f4c53945229354c05a78a8b750f54140144779411f9354c0efad484c50f54140de33b7e71e9354c0d4ddd0ef56f54140
  bbox:
  - -82.2989667
  - 35.916513
  - -82.2987613
  - 35.9167283
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000605 — Chase--Coletta House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://files.nc.gov/ncdcr/nr/YC0023.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

1914-15 1.5-story Craftsman bungalow, rectangular plan, front-gable roof with large gable dormers centered on either side, brick foundation, weatherboard + shingled gable ends, triangular purlin brackets, exposed rafter ends; porch on paired square posts on brick piers across recessed north front wrapping entire west side under attached hip roof, screened sleeping porch SW corner; 1/1 sash first floor, 3/1 tripled front/rear gables and paired side gables, polygonal one-story bays under dormers and east of entrance; red-brick corbelled chimneys east and south. Front = north (+v).

## Match decision

Chosen GERS `67991af7-45a8-402a-b314-2afac9cdf9f3` v2, score 115.0, dist 0.0 m,
area 375.8 m², candidate name 'Chase-Coletta House', sources OpenStreetMap, Microsoft ML Buildings.
score 115.0 point-in-footprint, dist 0.0m, area 375.8m2, named 'Chase-Coletta House', margin 79.9 over 1965 courthouse candidate; identity strong.
Anchor = footprint ring vertex-mean (-82.298864, 35.916620675000004), never the NRHP point
([-82.29879477399999, 35.91664706100005]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.6×22.4 m frame (u at -5°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.

Eave 4.6m, front-gable ridge 8.4m inferred from documented 1.5 stories; Overture height 5.92m not used as ridge. Palette WALL=[0.84, 0.79, 0.68, 1] ROOF=[0.32, 0.3, 0.3, 1] ACCENT=[0.2, 0.28, 0.24, 1],
texture clapboard. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 04000605 (independent judge J3)

Scores: 3.5/3/3/2.5/3 = 3.0
Verdict: HELD
Largest discrepancy: documented red-brick chimneys and brick foundation rendered in dark-green accent, and polygonal one-story bays under both dormers are missing
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: 1.5-story front-gable bungalow with large gable dormers centered on both sides is right; eave 4.6 m is tall for 1.5 stories and the wraparound porch is flat slabs, not the documented attached hip roof. Openings: 1/1 first floor and tripled 3/1 front/rear gables present, but paired side-gable windows and the polygonal bays (under dormers, east of entrance) are absent — sides are plain 3-window walls. Features: paired square posts simplified to singles, screened SW sleeping porch is a solid accent block, purlin brackets present. Materials: weatherboard/shingled gables not differentiated; chimneys/foundation green instead of red brick is a clear palette error. Footprint: named point-in-footprint match, rectangle = footprint, but porch slabs project ~1.9 m beyond it on north/west.

## Regression / detail check

Regression/detail: window rhythm regular, no regression complexity; dormers correctly gabled (not invented), chimneys at east/south as documented but wrong colour/material; no signage. Fix priority is palette + bays, not more ornament.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.
