---
nrhp_ref: 100009441
name: Clay Memorial Library
state: new-hampshire
county: cheshire
city: Jaffrey
address: 38 Main St.
gers_id: e4b3d5b9-1a32-4ced-baf0-a2134a6d3e02
overture_version: 2
status: held
lon: -72.02451176666666
lat: 42.81606371666667
eave_height_m: 8.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009441
sculpt: sculpt.py
anchor:
  lon: -72.02451176666666
  lat: 42.81606371666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000008991a57920152c08c6e18607a68454096eb6d33950152c0e38a8ba372684540f19b6791920152c06156838b7068454009128024910152c0ad29da6674684540bc9179e48f0152c08368ad6873684540ab88e4758e0152c04cb90c497768454008991a57920152c08c6e18607a684540
  bbox:
  - -72.0247315
  - 42.8159346
  - -72.0243201
  - 42.8162346
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009441 — Clay Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: Clay Memorial Library 1895-96 Romanesque Revival by Henry Martyn Francis, 2.5-story red brick, decorative red sandstone trim, slightly projected entrance pavilion with wide semicircular arch, carved owls at arch ends, lettering above arch (not modelled), library first floor/town offices second, large modern rear addition 1980. Footprint named Jaffrey Public Library, class library.

## Match decision

Top candidate e4b3d5b9 score51.2 dist2.8m name Jaffrey Public Library area541m2; 573m2 candidate 27m west rejected. Footprint includes rear addition; front block modelled NE, addition SW lower. Identity: confident (score>=34 + name). Chosen GERS `e4b3d5b9-1a32-4ced-baf0-a2134a6d3e02` v2,
score 51.2, dist 2.8 m, area 540.5 m², sources
OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.0245118, 42.8160637), never the NRHP point
(-72.02470328799996, 42.815958927000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at -38° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 8.2 m / total 11.6 m. Eave 8.2m/total 11.6m from 2.5-story Romanesque form; no Overture height used.

Stage 5 (fix, = candidate): 1980 rear addition differentiated as low flat-roofed pale block with parapet and rectangular ribbon windows vs historic brick hip block with arched windows; recessed door inside entrance arch, carved-owl blocks and lettering band added (letters not modelled).

## Judge reviews

# Judge review — 100009441 Clay Memorial Library
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: 1980 rear addition is modelled as a second brick hip-roofed block indistinguishable from the 1895-96 library — differentiate addition massing/material and verify roof form.
footprintProblem: complex
Identity is confident (named Jaffrey Public Library, 2.8m) and red brick/red sandstone palette with projected arched entrance pavilion matches web evidence.
Nomination is not digitized; the uniform arched windows on every elevation and large hip roofs are unverified.
Carved owls and lettering at the arch are absent; entrance arch reads orange/trim rather than recessed Romanesque opening.
Footprint includes the rear addition, so plan fit is complex rather than wrong, but historic-vs-modern reading is lost.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: 1980 addition's low flat-roofed pale form is invented differentiation — verify its actual massing/material; historic block still carries uniform arched windows on every elevation.
footprintProblem: complex
Improvement vs prior 3.20: addition now reads as a separate low block with parapet and regular ribbon windows, entry door recessed in the arch, owl blocks and lettering band added.
Owl/lettering treatment is crude blocking, the chimney is unverified, and with the nomination not digitized the addition form cannot pass on evidence.
