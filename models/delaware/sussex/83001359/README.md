---
nrhp_ref: '83001359'
name: Egglinton Hall
state: delaware
county: sussex
city: Milford
address: 700 SE 2nd St.
gers_id: aeb67805-dbe2-4af8-b2ad-e66d7e6b3479
overture_version: 4
status: finished
lon: -75.42054393333333
lat: 38.90956695
eave_height_m: 6.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001359
anchor:
  lon: -75.42054393333333
  lat: 38.90956695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000034e48eedebda52c099396e426b7443401025b5abebda52c08e017e326b744340dbe044f4ebda52c0e86c5c5a68744340a601cd31eada52c054234fed677443401719d302eada52c0a67796c569744340e7ab3f1deada52c04d744ccc697443406ba400ace9da52c0ebfd463b6e74434071c63027e8da52c0ce2c53dd6d744340f5030dece7da52c0afc5b82c707443409a289da3e9da52c085d041977074434077c5e7a9e9da52c07f6f2e5970744340528a0c61ebda52c0c0bae0c27074434034e48eedebda52c099396e426b744340
  bbox:
  - -75.4206515
  - 38.9094216
  - -75.4204054
  - 38.9096912
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001359 — Egglinton Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

2-story 5-bay center-hall frame main block (1828+, north) with 1-story rear wing (original c.1790 house), gable roof 3 regularly spaced dormers + interior gable-end chimneys, plain box cornice partial returns, 6/6 sash, center 2-story Greek Revival portico paired thin Doric columns with 2nd-floor door, wing gable dormers + two massive chimneys. Photos pp.1,3 viewed (duplicate front views, portico/dormers/shutters).

Match decision: top candidate chosen (score>=34); footprint L = main block north + rear wing south-west, splits follow outline notch. Portico protrudes north of ML outline (porch roof not captured). Anchor unverified.

Identity confidence: moderate-high — nearest large L footprint at 700 SE 2nd, main+wing plan matches text; no Overture name. Chosen GERS aeb67805-dbe2-4af8-b2ad-e66d7e6b3479 v4,
score 36.9, dist 3.1 m, area 346.8 m2,
Overture height 3.7645604610443115, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 3.1m']. NRHP point [-75.42038133499995, 38.90961159200003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.42054393333333, 38.90956695), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.6 m, total 11.0 m. Main eave 6.6/ridge 9.9, chimneys 11.0, wing eave 4.3/ridge 7.1 from photos; Overture height 3.76 not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

Final scores: 3.0/3.5/4.0/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Rear wing is overlong and its ridge rivals the main block, dwarfing the 5-bay house in the render.
footprintProblem: none

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render, Text Sec.7 (S-161) and duplicate front photos (cache-S2C).
Justification: Main block is correctly a 2-story 5-bay center-hall frame house: regular 6/6 sash with shutters, three regularly spaced dormers, interior gable-end chimneys, plain cornice band and the signature 2-story portico with paired thin Doric columns, balcony rail and second-floor door. White clapboard/dark roof palette matches. Deductions: the 1-story rear wing is modelled 20.9 m long with a 7.1 m ridge and six dormers, so it dominates the composition far beyond the original c.1790 house described; wing fenestration is invented regular rhythm; portico protrudes beyond the ML outline. L-footprint split follows the outline notch sensibly.
Identity: moderate-high — nearest large L footprint at 700 SE 2nd St, main+wing plan matches text; no Overture name, anchor unverified.
