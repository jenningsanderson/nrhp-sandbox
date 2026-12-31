---
nrhp_ref: 73001861
name: Hellenic Orthodox Church of the Assumption
state: utah
county: carbon
city: Price
address: 61 S. 2nd East
gers_id: 4b709c96-4eec-4871-b674-9616fa3fd99e
overture_version: 2
status: held
lon: -110.8069357
lat: 39.5983291
eave_height_m: 7.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001861
anchor:
  lon: -110.8069357
  lat: 39.5983291
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005a187d60a2b35bc037d263a593cc434054fc8458a2b35bc0ff36305e98cc43406fa4c74aa7b35bc088ec287398cc434075c0bf52a7b35bc0c0875cba93cc43405a187d60a2b35bc037d263a593cc4340
  bbox:
  - -110.8070876
  - 39.5982558
  - -110.8067838
  - 39.5984024
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 73001861 — Hellenic Orthodox Church of the Assumption

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Byzantine-plan yellow-brick church, cement foundation, central dome on square with round stained-glass windows in drum, 1940-41 entrance with two front towers and pedimented portico on columns, arched windows, cross finials. Photos pp.1-3 viewed (front portico/twin domed towers, long side elevation).

## Match decision

REASSIGNED to named candidate 4b709c96 'Assumption Greek Orthodox Church' (412.5 m2, 24.4 m, score 15.6): name convergence outweighs nearer unnamed rectangles fc0628aa/f401285c (635 m2 merged). Identity held: NRHP point offset, verify trace.
Anchor = footprint ring vertex-mean (-110.8069357, 39.5983291), never the NRHP
point [-110.80719542099996, 39.59859344000006]. Footprint 412.5 m2, dist 24.4 m,
score 15.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Assumption Greek Orthodox Church.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 7.0 m, total 13.5 m. Eave 7.0/dome top 13.5 m from photo proportion (towers+dome over 2-story nave); Overture height 5.28 m is ML eave-ish, not dome.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: taller twin towers with round domed caps+crosses and arched tower openings, explicit pediment triangle+4 columns+triple-arch entry, larger drum round windows, regular side arched bays; offset named footprint remains held. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 73001861 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Front twin towers are squat square pyramids and pedimented portico is barely readable, versus photo's tall domed towers, triple arches and columned portico.
footprintProblem: unsure-match

Fix instructions: Raise towers with round domed caps/crosses and arched openings, build explicit pediment+columns+triple-arch entry, add drum round windows and regular side arched bays; verify offset named footprint trace.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Twin domed towers/portico now read from the opposite azimuth but remain squat under a dominant roof slab; yellow brick reads beige and drum windows are token-sized.
footprintProblem: unsure-match
Regression check: Improved vs stage-3 (taller towers, pediment/columns, side arches); no regression in bay rhythm or silhouette detail (crosses retained, not spires).
