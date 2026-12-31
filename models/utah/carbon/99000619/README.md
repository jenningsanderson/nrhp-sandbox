---
nrhp_ref: 99000619
name: Clerico Commercial Building
state: utah
county: carbon
city: Spring Glen
address: 4985 N. Spring Glen Rd.
gers_id: 48290f54-9217-4c4e-aad4-238940f650eb
overture_version: 1
status: held
lon: -110.85980565
lat: 39.673497749999996
eave_height_m: 5.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000619
anchor:
  lon: -110.85980565
  lat: 39.673497749999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cd63833b06b75bc0c896e5eb32d643409ef98b8f05b75bc03d5fb35c36d64340675023e307b75bc049d9226937d64340aefce88a08b75bc0a48cb80034d64340cd63833b06b75bc0c896e5eb32d64340
  bbox:
  - -110.8598964
  - 39.673429
  - -110.8597144
  - 39.673566
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 99000619 — Clerico Commercial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1914 single-story one-part commercial block, stone masonry, flat rectangular east front with 5-bay fenestration window-door-door-window-window under ~1 ft concrete lintel spanning openings, large stone wall above with projecting cap, parapet stepping down north/south in 3 segments, flat-pitched built-up roof, brick chimneys in side parapets, south entry+3 windows, shed-roof basement stair structure south. Photos pp.1-4 viewed.

## Match decision

Top candidate point-in score 90, 152.5 m2 angled trace. Confident.
Anchor = footprint ring vertex-mean (-110.85980565, 39.673497749999996), never the NRHP
point [-110.85987003599996, 39.673463568000045]. Footprint 152.5 m2, dist 0.0 m,
score 90.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.2 m, total 5.6 m. Parapet 5.2/total 5.6 m tall single story from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: five-bay stone front enlarged (window-door-door-window-window) under continuous concrete lintel, large stone wall/cap above, parapet stepping down in 3 segments each side, side entry/windows enlarged, shed basement stair, stone tone/texture. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 99000619 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Five-bay stone front reads as three openings; stepped parapet and stone masonry are missing.
footprintProblem: none

Fix instructions: Restore window-door-door-window-window under continuous concrete lintel, large stone wall/cap above, parapet stepping down in 3 segments each side, side entry/windows, shed basement stair, stone texture/tone.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Five-bay front now reads under the lintel, but stone masonry is smooth beige banding and stepped parapet/cap are weak; shed stair token.
footprintProblem: none
Regression check: Improved vs stage-3 (5 openings vs 3, darker glass, parapet steps); no regression.
