---
nrhp_ref: 80003967
name: Salina Presbyterian Church
state: utah
county: sevier
city: Salina
address: 204 S. 1st East
gers_id: 51e92740-069e-48c6-b1af-1fecd082a855
overture_version: 2
status: held
lon: -111.858598475
lat: 38.95455775
eave_height_m: 4.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003967.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003967.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003967
anchor:
  lon: -111.858598475
  lat: 38.95455775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b22b2d23f5f65bc0ca2c8c3e307a43401767672cf5f65bc0bfe666c92d7a4340d2c6116bf1f65bc0e93702a72d7a4340a22b6c61f1f65bc0f37d271c307a4340b22b2d23f5f65bc0ca2c8c3e307a4340
  bbox:
  - -111.8587142
  - 38.9545182
  - -111.8584827
  - 38.9545973
publishable: false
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
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 80003967 — Salina Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

1884 Crosby Memorial Chapel: one-story gable-roofed native stone church, rough-faced coursed ashlar, wooden three-part belfry atop symmetrical east front gable, single central entrance flanked by two windows, four tall shuttered windows north/south, shed-roofed frame rear (west) addition, two brick ridge chimneys, crossed bargeboards. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 16.2m (score 23.8), 164.6m2 20.0x8.7m E-W trace; east-front nave axis and address converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.858598475, 38.95455775), never the NRHP point [-111.85834752999995, 38.954650368000046].
Footprint 164.6 m2, dist 16.2 m, score 23.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.8 m, total 12.0 m. Eave 4.8m, ridge 7.4, belfry to 12.0 from photo; Overture ML 3.0 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): three-part belfry rebuilt on east gable (base, open arched stage, tall spire + weathervane); crossed bargeboards, shuttered tall arch windows four per side, central east entrance, frame rear addition lightened, ridge chimneys scaled/seated. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/3/3 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003967 Salina Presbyterian Church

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
Largest discrepancy: The three-part wooden belfry atop the east front gable is a tiny floating pyramid on posts; photos show a tall open arched belfry stage under a steep shingled spire with weathervane, roughly doubling the gable height.
footprintProblem: unsure-match

## Fix instructions
1. Rebuild belfry: base stage on the east gable ridge, open arched section, tall steep spire (to ~12 m) with finial/weathervane.
2. Add crossed bargeboards on the front gable and shuttered tall windows, four per north/south side.
3. Single central east entrance flanked by two windows — currently door sits at a corner; keep shed-roofed frame rear (west) addition subordinate and in frame material.
4. Two brick ridge chimneys are present but oversized/plain; refine. Confirm assumptive match.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Three-part belfry is seated on the east gable but the spire is short and wide-capped versus the tall steep shingled spire with weathervane in the detail photo.
footprintProblem: unsure-match
Regression check: Belfry, crossed bargeboards, shuttered arch windows and rear addition improve on stage 3; regression: side windows tall/black, chimneys small. Detail: spire and weathervane form present but under-height.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
