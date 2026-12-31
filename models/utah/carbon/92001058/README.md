---
nrhp_ref: 92001058
name: Harmon, Oliver John, House
state: utah
county: carbon
city: Price
address: 211 S. 200 East
gers_id: 82c1a94b-ed59-40d6-8d52-84ca27f4874a
overture_version: 1
status: held
lon: -110.80692185000001
lat: 39.596341475
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001058
anchor:
  lon: -110.80692185000001
  lat: 39.596341475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e29cc717a3b35bc058e2016553cc4340e29cc717a3b35bc0751d4f7056cc4340e1794e1fa6b35bc009dd257156cc4340e1794e1fa6b35bc058e2016553cc4340e29cc717a3b35bc058e2016553cc4340
  bbox:
  - -110.8070143
  - 39.596295
  - -110.8068294
  - 39.596388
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

# 92001058 — Harmon, Oliver John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1908 1.5-story frame Queen Anne cross-wing house, prominent gables, irregular plan, asymmetrical facade, large bay windows (north bay with segmental hip roof over short second-floor windows; south main-level bay), patterned shingle gable ends (diamond/half-round), decorative octagon shingle band, covered porch on pedestals, pair of brick chimneys at east-extension hip ridge. Photos pp.1-4 viewed.

## Match decision

Top candidate score 37.4, 2.6 m, 163 m2; margin large. Confident.
Anchor = footprint ring vertex-mean (-110.80692185000001, 39.596341475), never the NRHP
point [-110.80699756599995, 39.59641173700004]. Footprint 163.0 m2, dist 2.6 m,
score 37.4, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.6 m. Eave 5.6/ridge 8.6 m 1.5-story cross-gable from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: cross-wing gable hierarchy clarified (gable-end shingle triangles+bands), north bay segmental hip + south bay glazing enlarged, patterned/diamond shingle gable ends and octagon band, porch pedestals enlarged, paired chimneys, denser regular windows. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 92001058 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/3/2/4 = 2.80
Verdict: HELD
Largest discrepancy: Intersecting roof planes are oversized/muddled and patterned-shingle gables, bay windows and porch pedestals barely read.
footprintProblem: none

Fix instructions: Clarify cross-wing gable hierarchy, north bay segmental hip + south bay, patterned/diamond shingle gable ends and octagon band, porch on pedestals, paired chimneys, denser regular windows.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cross-wing gables, bays, porch and paired chimneys read, but roof planes remain oversized/muddled and patterned-shingle gable detail is only banding.
footprintProblem: none
Regression check: Improved vs stage-3 (bay glazing, shingle bands, denser regular windows); no regression.
