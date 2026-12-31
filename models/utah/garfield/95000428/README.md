---
nrhp_ref: 95000428
name: Loop C Comfort Station
state: utah
county: garfield
city: Bryce Canyon
address: N. Campground, Bryce Canyon National Park
gers_id: 2400ccec-51af-4322-bd52-5464a7991763
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.16645355
lat: 37.63642345
eave_height_m: 2.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000428
anchor:
  lon: -112.16645355
  lat: 37.63642345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3499a3fa60a5cc053f245d675d14240bc862a46a70a5cc09f6fb0dc77d14240097dfa19a80a5cc0ff356acf76d1424010406a13a70a5cc0b2b8ffc874d14240c3499a3fa60a5cc053f245d675d14240
  bbox:
  - -112.1665101
  - 37.6363765
  - -112.166397
  - 37.6364704
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000428 — Loop C Comfort Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Loop C Comfort Station (HS-36), North Campground Bryce Canyon: one-story rectangular log building, ventral saddle notches flush ends, cement-mortar daubing, side-facing gable wood-shingle roof doubled every fifth course, exposed rafter ends, pipe vents, central utility entry with vertical tongue-and-groove door, hopper frosted windows (Section 7; Photos pp.1-2 viewed).

## Match decision

Nearest 2400ccec 50 m2 at 68.0 m; size/type convergence with Loop D station (47 m2) and campground-loop pattern, and Bryce Inn (184 m from this trace, large irregular building) rejected as owner of this trace. Identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-112.16645355, 37.63642345), never the NRHP
point [-112.16584623199998, 37.63613399500008]. Footprint 50.0 m2, dist 68.0 m,
score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 2.8 m, total 4.4 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

spurious chimney replaced with two pipe vents; regular frosted hopper rhythm, central utility door with privacy screen, saddle-notch log-end blocks at corners, log-course bands + clapboard/log texture, exposed rafter ends. Loop C identity (68 m) still unverified.

## Judge reviews

# Judge — 95000428 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3/2.5/2.5/2 = 2.70
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Log gable form reads but identity is 68 m from NRHP point; spurious chimney replaces pipe vents, hopper/privacy-screen rhythm incomplete.

Fix instructions: Verify Loop C identity vs Loop D/Bryce Inn traces, replace chimney with pipe vents, add central utility door, frosted hoppers, saddle-notch log ends and doubled-course shingle roof.

## Re-judge (stage 5)

Re-judge scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Identity unproven: Loop C trace 68 m from NRHP point, cache does not prove it vs Loop D/Bryce Inn; privacy screen reads as garbled triangle.
footprintProblem: unsure-match
Regression check: Hopper rhythm regular; privacy screen triangular/overlapping artifact; gable roof correct but steep/oversized; log bands only lower wall, silhouette generic cabin.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Pipe vents, central door, notch ends and log/daubing bands improved, but Loop C identity-unproven stays HELD.
