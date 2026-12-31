---
nrhp_ref: 89001999
name: US Post Office--Richfield Main
state: utah
county: sevier
city: Richfield
address: 93 N. Main
gers_id: 7bc80b6d-13c1-4c41-a80b-6c75d7a266b4
overture_version: 3
status: held
lon: -112.0851389
lat: 38.76922243333333
eave_height_m: 8.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001999.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001999.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001999
anchor:
  lon: -112.0851389
  lat: 38.76922243333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004fa3daf170055cc066f3dd5273624340b4de14fb70055cc0d3aa4ce77962434018af1e9c74055cc0b0308edb79624340dcf2919474055cc03be4c171746243402404503173055cc024a2f37574624340fb84a22f73055cc02a37514b736243404fa3daf170055cc066f3dd5273624340
  bbox:
  - -112.0852423
  - 38.7691435
  - -112.0850186
  - 38.7693452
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
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 89001999 — US Post Office--Richfield Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Neo-Classical post office: two-story brick on raised basement, symmetrical five-bay east facade, three round-arch central bays (centered entry, Palladian windows), flat-arch end windows, paired upper windows, sandstone water table/belt/coping/entablature, granite entry steps, flat roof, small rear addition. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in, score 90, name 'Richfield Post Office', 397.9m2 at 93N Main. Strong match.
Anchor = footprint ring vertex-mean (-112.0851389, 38.76922243333333), never the NRHP point [-112.08506919999996, 38.76920620200008].
Footprint 397.9 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Richfield Post Office'.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.2 m. Eave 8.6m incl. raised basement + shortened second story, parapet 9.2 from photo; Overture ML 4.0 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): flat roof behind parapet with sandstone entablature/coping, belt course and water table; five-bay east facade with sandstone arch surrounds, Palladian sidelights, flat-arch end windows, full-size paired upper windows; red brick, rear addition openings/parapet. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/2/4 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 89001999 US Post Office--Richfield Main

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/2/2/4 = 2.80
Verdict: HELD
Largest discrepancy: Neo-Classical sandstone entablature/coping, belt course and water table are missing, flat roof is a dark pyramid slab, upper paired windows are tiny slits, and red brick is rendered tan — the five-bay east facade with three round-arch central bays barely reads.
footprintProblem: none

## Fix instructions
1. Flat roof behind parapet with sandstone coping/entablature band; sandstone belt course and water table; raised basement.
2. East facade: five bays, three central round-arch bays (centered entry, Palladian windows), flat-arch end windows, paired upper windows at full size.
3. Red brick with light sandstone trim contrast; granite entry steps.
4. Keep small rear addition subordinate (present but blank); add its openings.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Five-bay east facade's three round-arch central bays/Palladian sidelights remain weak, upper windows are small, and a protruding slab on the side/rear addition reads as mangled geometry.
footprintProblem: none
Regression check: Flat roof, entablature/belt/water-table bands and red brick improve on stage 3; regression: side slab and slit openings. Detail: sandstone surrounds suggested, granite steps present.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
