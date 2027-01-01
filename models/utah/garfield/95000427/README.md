---
nrhp_ref: 95000427
name: Rainbow Point Comfort Station and Overlook Shelter
state: utah
county: garfield
city: Bryce Canyon
address: Bryce Canyon National Park
gers_id: 9ddcdd36-bf4a-4e66-bbe8-4395bad58225
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.24016602500001
lat: 37.47559015
eave_height_m: 2.9
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000427
anchor:
  lon: -112.24016602500001
  lat: 37.47559015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000041c351a85d0f5cc0edbb22f8dfbc4240b77a4e7a5f0f5cc0e60c20d7e1bc4240f90a1c1a600f5cc0cfd0894ee0bc42404db38a485e0f5cc0d67f8c6fdebc424041c351a85d0f5cc0edbb22f8dfbc4240
  bbox:
  - -112.2402406
  - 37.4755382
  - -112.2400914
  - 37.4756421
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000427 — Rainbow Point Comfort Station and Overlook Shelter

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Rainbow Point Comfort Station (HS-58) and Overlook Shelter (HS-59), Bryce Canyon: comfort station one-story rectangular wood frame on native-stone footings, horizontal V-joint shiplap with vertical half-log joint covers, hip wood-shingle roof, exposed log rafter ends, six-light hopper windows, entries north/east/south with plank doors; open log overlook shelter at rim not modelled (Section 7; Photos pp.1-4 viewed).

## Match decision

Two-building record: candidates 9ddcdd36 (72 m2, 35.7 m NW) and 22cf1e48 (54 m2, 42.7 m S) flank point as comfort-station/shelter pair; larger trace taken as comfort station by size convergence, identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-112.24016602500001, 37.47559015), never the NRHP
point [-112.23990670799998, 37.47530472200003]. Footprint 72.0 m2, dist 35.7 m,
score 4.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 2.9 m, total 4.5 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

hip roof lowered with wide eaves + exposed rafter ends, small regular six-light hopper windows, plank doors on three sides, vertical half-log joint covers over shiplap, stone footings. HS-58 vs HS-59 identity still held.

## Judge reviews

# Judge — 95000427 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2/2/3/2.5 = 2.50
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Oversized hip roof over generic block; six-light hopper windows, plank entries, exposed rafter ends and shiplap/half-log covers missing; comfort-station vs shelter identity held.

Fix instructions: Confirm 72 m2 trace is HS-58 (not HS-59 shelter), add hopper windows, N/E/S plank doors, exposed log rafter ends, V-joint shiplap with half-log joint covers, stone footings.

## Re-judge (stage 5)

Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Identity unproven: 72 m2 trace 35.7 m from point not proven HS-58 comfort station vs HS-59 shelter in cache; hip roof still oversized vs photo.
footprintProblem: unsure-match
Regression check: Hopper windows/plank doors regular; rafter ends read as small floating ticks at eave; hip roof correct form but too tall/large; stone footings visible.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Shiplap/half-log covers, hoppers, three plank doors and footings added, but identity-unproven (HS-58/59) stays HELD.
