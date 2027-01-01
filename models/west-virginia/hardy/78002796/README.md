---
nrhp_ref: '78002796'
name: Mathias, John, House
state: west-virginia
county: hardy
city: Mathias
address: WV 259
gers_id: d09c9957-2983-4de2-8f69-fed98d264882
overture_version: 2
status: finished
held_reason: null
lon: -78.86702926000001
lat: 38.87744384
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002796.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002796.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002796
anchor:
  lon: -78.86702926000001
  lat: 38.87744384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de1e84807cb753c0654e3c0c5270434019d5d8147eb753c07110638852704340d1ddbfc37eb753c0264344204d7043406187d62f7db753c0af40f4a44c704340de1e84807cb753c0654e3c0c52704340
  bbox:
  - -78.8671121
  - 38.877339
  - -78.866974
  - 38.8775187
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002796 — Mathias, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: two hewn-log houses joined frame dog-trot, each two-story rectangle, older c.1797 longer/narrower, newer c.1825, exterior stone gable-end chimneys, differing roof heights, regular fenestration older / haphazard newer, 6/6 sash, double porch front older (roof continuation), one-story porch newer, weatherboarding overall, metal roof. Exact-name candidate 'John Mathias Homestead' score48.5. Model two units + connector in one footprint.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/78002796-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 48.5, dist 6.5m, area 158.1m2, name John Mathias Homestead, evidence ['dist 6.5m', "name-sim 0.60 'John Mathias Homestead'"]; flag: exact-name homestead; two units one footprint.
Anchor = footprint ring vertex-mean (-78.86702926000001, 38.87744384), never the NRHP point [-78.86711893599994, 38.877551700000026].
Footprint 158.1 m2, dist 6.5 m, score 48.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name John Mathias Homestead.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (clapboard), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.6 m. 2 stories, differing gable heights per text.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 78002796 Mathias, John, House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two two-story weatherboarded log units at differing roof heights with exterior stone end chimneys and front porches in one exact-name footprint.

Final scores: 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: fenestration clustered/overlapping on older unit and dog-trot connector/double-vs-single porch distinction weak
footprintProblem: merged
