---
nrhp_ref: 78002651
name: Notre Dame de Lourdes Catholic Church
state: utah
county: carbon
city: Price
address: 200 N. Carbon Ave.
gers_id: ff47cd80-ddec-46a6-ae20-7fe21f8ea039
overture_version: 3
status: held
lon: -110.81089466666667
lat: 39.60266276666667
eave_height_m: 5.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002651
anchor:
  lon: -110.81089466666667
  lat: 39.60266276666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004242942fe8b35bc01118906225cd43401e3b037ee8b35bc0e798e26025cd4340a1bdfa78e8b35bc00daf7f3221cd4340c1ba3b7ce3b35bc0ef67c24021cd43408c1aa77ce3b35bc01871a6ae21cd4340c2bdd7b5e2b35bc0d7af2ab121cd434015bc32b9e2b35bc082774da324cd4340a9786d80e3b35bc0c438c9a024cd43403e384481e3b35bc0c951256f25cd4340fbf1f2cfe7b35bc0a5d7666325cd4340c5515ed0e7b35bc0750b13fc25cd4340d7016b30e8b35bc0e14b3cfb25cd43404242942fe8b35bc01118906225cd4340
  bbox:
  - -110.8110652
  - 39.6025756
  - -110.8107123
  - 39.6027217
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 78002651 — Notre Dame de Lourdes Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Story-and-half painted-brick church on high basement, 3 bays front x 5 deep, medium gable roof gable-end to front (west), recessed full-width front porch on four square brick pillars, wide front steps, central door flanked by stained-glass triple windows, rose window + Gothic windows in gable, cross on small cupola at peak, Gothic side windows, rear chimney. Photos pp.1-4 viewed.

## Match decision

Named top candidate 'Notre Dame de Lourdes Catholic Church', point-in, score 115, 412.8 m2. Confident.
Anchor = footprint ring vertex-mean (-110.81089466666667, 39.60266276666667), never the NRHP
point [-110.81097543499999, 39.60266253800006]. Footprint 412.8 m2, dist 0.0 m,
score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Notre Dame de Lourdes Catholic Church.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.2 m, total 9.8 m. Eave 5.2/ridge 9.0, cupola cross 9.8 m from photo proportion; Overture height 5.77 m approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: explicit west gable face: large rose window, Gothic pair, cross cupola enlarged; recessed porch 4 square pillars with capitals, wide steps, central door + triple stained-glass windows enlarged, five Gothic side bays enlarged. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 78002651 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Front gable identity is weak: rose/Gothic gable windows and triple stained-glass flanking door are tiny/absent under an oversized roof plane.
footprintProblem: none

Fix instructions: Make west gable face explicit with large rose window, Gothic pair, cross cupola; recessed porch on four square pillars, wide steps, central door + triple windows, five Gothic side bays.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: West gable identity (rose window, Gothic pair, triple stained-glass, cross cupola) is still barely readable under the oversized roof plane; porch pillars/steps token-sized.
footprintProblem: none
Regression check: Slightly improved vs stage-3 (denser Gothic side bays, darker glass); no regression, but front-face features did not land at readable scale.
