---
nrhp_ref: 95000429
name: Loop D Comfort Station
state: utah
county: garfield
city: Bryce Canyon
address: N. Campground, Bryce Canyon National Park
gers_id: 9b0f2781-11ba-4119-bfbc-fccb84b52ed7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.167059425
lat: 37.63496015
eave_height_m: 2.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000429
anchor:
  lon: -112.167059425
  lat: 37.63496015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000b197e26b10a5cc02fa292df47d14240ecce24fbb10a5cc0e899a8ef46d142409aa5530db10a5cc036e103e044d14240824f1839b00a5cc07de9edcf45d142400b197e26b10a5cc02fa292df47d14240
  bbox:
  - -112.1671131
  - 37.6349144
  - -112.1670058
  - 37.6350059
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000429 — Loop D Comfort Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Loop D Comfort Station (HS-37), North Campground Bryce Canyon: one-story rectangular log on concrete foundation, ventral saddle notches flush ends, portland-cement daubing, side-facing gable wood-shingle roof doubled every fifth course, pipe vents, east utility entry with tongue-and-groove door + four hopper windows, north/south entries with privacy screens, west four hoppers (Section 7; Photos pp.1-2 viewed).

## Match decision

Nearest 9b0f2781 47 m2 at 19.1 m (<=25 m convergence, assumptive). Identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-112.167059425, 37.63496015), never the NRHP
point [-112.16695827499996, 37.634771030000024]. Footprint 46.8 m2, dist 19.1 m,
score 20.9, sources ['OpenStreetMap'], name None.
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

clustered overlapping front windows replaced with documented rhythm: east door + four hoppers, west four hoppers, north/south entries with privacy screens; spurious chimney replaced with pipe vents; log/daubing bands + notch ends. Identity still assumptive.

## Judge reviews

# Judge — 95000429 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/2.5/2.5/2.5 = 2.70
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Clustered overlapping front windows break the documented regular hopper rhythm; spurious chimney, identity assumptive at 19 m.

Fix instructions: Regularise east door + four hoppers and west four hoppers, N/S entries with privacy screens, pipe vents not chimney, log/daubing texture; confirm identity.

## Re-judge (stage 5)

Re-judge scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven: Loop D trace assumptive at 19.1 m, cache does not prove HS-37 identity; front windows still clustered/overlapping X shapes.
footprintProblem: unsure-match
Regression check: East/west hopper count documented but visible cluster overlaps; no floating features; gable roof steep; privacy screens/log bands present.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Pipe vents, screens and log texture improved, but openings <3 and Loop D identity-unproven stays HELD.
