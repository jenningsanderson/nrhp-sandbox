---
nrhp_ref: 89001994
name: US Post Office--Eureka Main
state: utah
county: juab
city: Eureka
address: Main and Wallace
gers_id: ce1e253f-1e62-4bfb-85ae-ddec20f086e8
overture_version: 2
status: held
lon: -112.119147425
lat: 39.954535587500004
eave_height_m: 5.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001994
anchor:
  lon: -112.119147425
  lat: 39.954535587500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002c89473d9f075cc0285d9fde31fa43409bf00170a2075cc0dcb122b42ffa4340d1652085a1075cc02b89ec832cfa4340bab3c068a0075cc0e3a8dc442dfa4340a22cd736a0075cc08abf37972cfa434091c481469f075cc054eef4392dfa434073abd6789f075cc0d75647e92dfa43402c5ed1529e075cc03673edb02efa43402c89473d9f075cc0285d9fde31fa4340
  bbox:
  - -112.1192894
  - 39.9544835
  - -112.1190383
  - 39.9546469
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 89001994 — US Post Office--Eureka Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story stucco Eureka Post Office on raised concrete basement, 5 flat-arched bays north front (centered entry, 2 window bays each side), double glass-panel doors in shallow alcove with pilasters/entablature/triglyphs/shield/dentils, lanterns, 8/8 double-hung windows, flat tar roof, Spanish-tile parapet coping, split entry stairs. Photos pp.1-2 viewed.

## Match decision

Top/nearest candidate score 32.5, 7.5 m, 227.2 m2 angled trace (Main/Wallace corner); margin over next. Accept nearest <=25 m.
Anchor = footprint ring vertex-mean (-112.119147425, 39.954535587500004), never the NRHP
point [-112.11902803799995, 39.95466721400004]. Footprint 227.2 m2, dist 7.5 m,
score 32.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.6 m, total 6.0 m. Parapet 5.6/total 6.0 m raised basement+1 story from photo; Overture height 5.73 m corroborates.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: 5 flat-arched bays enlarged with centered double doors in pilaster/entablature alcove (triglyphs/shield/dentils), 8/8 windows, lanterns, split stairs, Spanish-tile parapet coping (terracotta), raised basement, chimney enlarged. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 89001994 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Five-bay north front and entry alcove/entablature are barely readable; Spanish-tile coping and chimney are missing/token.
footprintProblem: none

Fix instructions: Build 5 flat-arched bays with centered double doors in pilaster/entablature alcove (triglyphs/shield/dentils), 8/8 windows, lanterns, split stairs, tile parapet coping, raised basement.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Spanish-tile coping edge and chimney now present, but 5-bay north front and pilaster/entablature entry alcove still do not read; dark flat roof slab dominates.
footprintProblem: none
Regression check: Slightly improved vs stage-3 (coping, darker glass); no regression, facade fix under-scaled.
