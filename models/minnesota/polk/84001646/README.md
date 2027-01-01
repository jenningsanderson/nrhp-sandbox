---
nrhp_ref: '84001646'
name: Crookston Carnegie Public Library
state: minnesota
county: polk
city: Crookston
address: N. Ash St. at 2nd Ave.
gers_id: 62fbbb7b-13ef-4d87-96b0-ee8077b746f3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.60482718
lat: 47.77375519
eave_height_m: 6.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001646
sculpt: sculpt.py
anchor:
  lon: -96.60482718
  lat: 47.77375519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003d00f3dab62658c05a828c800ae347407286e28eb72658c04318e4d308e3474014b58f70b52658c0cda5023807e34740f7e39b12b52658c00876fc1708e34740d3c89d88b42658c05bea20af07e3474063e5e14eb32658c0cbf5b6990ae34740bca074d8b32658c0778192020be347403fb03e79b32658c0719010e50be3474002a6c28eb52658c041063c7a0de34740ccbd761fb62658c04d7276210ce3474020741ab3b62658c035bade910ce347402b7b5c65b72658c0060e68e90ae347403d00f3dab62658c05a828c800ae34740
  bbox:
  - -96.6049535
  - 47.7736578
  - -96.6046941
  - 47.7738488
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001646 — Crookston Carnegie Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1907-08 single-story Neo-Classical library, buff pressed brick on high raised basement of dressed stone, essentially rectangular with shallow rear projection and front entry, pedimented portico with four Ionic columns, round window in garland in tympanum, parapet roof with modest cornice/dart-and-egg molding, central dome removed, large square basement windows, main-floor rectangular windows with stained-glass transoms separated by raised brick pilasters, stone belt course above lintels, double-door entry between narrow windows. Photos viewed: portico front, side four tall windows, raised stone basement, 1907 cornerstone.

## Match decision

Chosen GERS `62fbbb7b-13ef-4d87-96b0-ee8077b746f3` v2, score 38.0, dist 2.0 m,
area 252.7 m², sources OpenStreetMap, Microsoft ML Buildings.
REJECTED top candidate 6070c963 (score 46.3, name-sim, 1518m2 diamond ML footprint covering block, wrong shape/size for single-story Carnegie). Chosen 62fbbb7b score 38.0, dist 2.0m, area 252.7m2: main 11x18.2m block with NW portico projection and SE rear projection exactly as nominated; margin over remaining candidates large. Identity confident despite rejecting name-sim top.
Anchor = footprint ring vertex-mean (-96.60482718, 47.77375519), never the NRHP point
(-96.60496380199999, 47.77373162300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at -29.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 7.6 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — polk 84001646 Crookston Carnegie Public Library

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 2.5/2/1.5/2.5/3.5 = 2.40
Verdict: HELD
Largest discrepancy: pedimented four-Ionic-column portico and round tympanum window are not readable; blank rear projection dominates the render
footprintProblem: none

Critique: Massing/roof: single-story parapeted block with rear projection is present, but proportions read as a plain slab and the front entry mass is lost. Openings/bays: tall main windows and basement windows are far too sparse for the documented pilaster-separated rhythm. Features: portico columns, pediment, garland round window, cornice/dart-and-egg molding and belt course are absent or illegible. Materials/color: buff brick rendering beige is plausible, but raised dressed-stone basement is not distinguished. Footprint: rejecting the 1518 m2 diamond name-similarity candidate was correct; chosen 252.7 m2 plan with portico/rear projections fits the nomination.
Regression/detail: windows that exist are regular but too few; no statue/spire issue; signage/cornerstone lettering not modelled (acceptable), no chimney/dormer documented.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
