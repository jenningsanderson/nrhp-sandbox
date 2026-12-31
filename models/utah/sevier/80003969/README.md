---
nrhp_ref: 80003969
name: Sevier Ward Church
state: utah
county: sevier
city: Sevier
address: E of Sevier U.S. 89
gers_id: e0f59a5e-ec43-4560-be09-4f322db234ad
overture_version: 2
status: held
lon: -112.25017366666667
lat: 38.5954269
eave_height_m: 5.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003969.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003969.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003969
anchor:
  lon: -112.25017366666667
  lat: 38.5954269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fe63213a04105cc0cd7bf722354c4340468ce8e802105cc097f26b35354c43408d695cee02105cc02cf4c132364c4340f998b44e01105cc049699148364c4340f9afbd6001105cc0f48cd882394c434045589e5104105cc00ca1945a394c4340fe63213a04105cc0cd7bf722354c4340
  bbox:
  - -112.2502636
  - 38.5953716
  - -112.2500798
  - 38.5955051
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 80003969 — Sevier Ward Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

1928-29 LDS ward church: white-painted rough-faced ashlar, split-level raised ground floor + full basement, rectangular gable-roofed temple-like central mass with return cornices, extending gabled east pavilion (Greek returns, fanlight, diamond window, round-arch doorway) and similar south pavilion, five round-arch windows north, three south. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 15.5m (score 24.5), 193.6m2 16.0x14.8m trace east of Sevier on US-89; pavilion massing size converges. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-112.25017366666667, 38.5954269), never the NRHP point [-112.25009178199997, 38.595262440000056].
Footprint 193.6 m2, dist 15.5 m, score 24.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.6 m. Eave 5.8m raised floor, ridge 8.6 from photos; Overture ML 3.1 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): east/south pavilions cleaned to projecting gabled volumes with pedimented gable faces and Greek-return bands, fanlight/diamond retained; chimney seated on ridge at west end; white-painted ashlar colour. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/3/3 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003969 Sevier Ward Church

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: East and south gabled pavilions with Greek returns, fanlight, diamond window and round-arch doorways are mangled into triangular folded geometry, and a chimney floats detached above the roof; the temple-like central mass and return cornices do not read.
footprintProblem: unsure-match

## Fix instructions
1. Rebuild pavilions as clean projecting gabled volumes with return cornices/pedimented gable faces, fanlight + diamond window in the east gable, round-arch doorways.
2. Seat the chimney on the roof slope/ridge — remove the floating chimney.
3. Round-arch windows: five north, three south, regular size/rhythm; basement windows in the raised split-level base.
4. White-painted ashlar should read near-white, not tan. Confirm assumptive 15.5 m match.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: East/south pavilions are cleaner but read as small annexes under an oversized main roof; Greek returns, fanlight/diamond and round-arch doorways are not legible and side windows are tall slits.
footprintProblem: unsure-match
Regression check: Folded pavilion geometry and floating chimney of stage 3 are fixed; regression: openings narrowed/merged. Detail: chimney now seated on ridge, pavilion pediments present but weak.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
