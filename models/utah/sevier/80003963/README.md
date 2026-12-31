---
nrhp_ref: 80003963
name: Monroe Presbyterian Church
state: utah
county: sevier
city: Monroe
address: 20 E. 100 North
gers_id: 147358cd-d484-45a0-ab03-a631915850e7
overture_version: 2
status: held
lon: -112.1219189375
lat: 38.633992275
eave_height_m: 4.8
total_height_m: 12.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003963
anchor:
  lon: -112.1219189375
  lat: 38.633992275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000132e3fcbce075cc0389f3a56295143400d2950d5ce075cc095a6f74322514340d932cf00cd075cc0eea9413d22514340323619facc075cc099993ee02651434026cd7a8ccd075cc0c218ece12651434032ee618acd075cc027f2c92f285143402cd505bccc075cc068b3452d28514340025658bacc075cc0fde2ad4e29514340132e3fcbce075cc0389f3a5629514340
  bbox:
  - -112.1219991
  - 38.6338574
  - -112.1218706
  - 38.634074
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

# 80003963 — Monroe Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

1884 one-story gable-roofed native stone Presbyterian church, rough-faced coursed ashlar, wooden belfry atop symmetrical front (south) gable: shingled truncated-pyramid base, open arched section on eight columns, tall steep flared hip roof; two front entrances, four tall 4/4 windows each east/west side, bargeboard gable decoration. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 13.8m (score 26.2), 223.2m2 11.2x23.9m N-S trace; long nave axis and 20E100N address converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-112.1219189375, 38.633992275), never the NRHP point [-112.12196842299994, 38.633733490000054].
Footprint 223.2 m2, dist 13.8 m, score 26.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.8 m, total 12.5 m. Eave 4.8m nave, ridge 7.6, belfry spire to 12.5 from photo; Overture ML 5.1 approx eave only.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): belfry rebuilt in three parts at photo scale (shingled truncated-pyramid base, open arched stage with corner columns, tall aligned square spire + finial); nave roof steepened; four tall arch windows per side, two front entrances. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/2/2/3/3 = 2.60 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003963 Monroe Presbyterian Church

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: The belfry — shingled truncated-pyramid base, open arched section on eight columns, tall steep flared hip spire (belfry detail photo) — is rendered as a tiny floating pyramid on four posts, far too small and low; it is the church's silhouette.
footprintProblem: unsure-match

## Fix instructions
1. Rebuild belfry in three parts at photo scale: truncated-pyramid shingled base on the front (south) gable, open arched belfry stage, tall steep flared spire to ~12.5 m.
2. Steepen nave roof pitch and add bargeboard gable decoration.
3. Four tall 4/4 windows on each east/west side, evenly spaced; current side shows ~2 openings plus a slit. Two front entrances on the symmetrical south front.
4. Confirm assumptive 13.8 m match / nave axis before raising footprint score.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Belfry is present and seated but its spire is short/squat versus the tall steep flared spire in the belfry detail photo; nave is long and low with narrow slit windows.
footprintProblem: unsure-match
Regression check: Three-part belfry and regular four-window sides improve on stage 3's floating pyramid; regression: windows narrowed to slits. Detail: spire (not statue) and finial present, open arched stage under-scaled.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
