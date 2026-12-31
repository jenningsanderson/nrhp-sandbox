---
nrhp_ref: 75000235
name: Salisbury Academy Building
state: new-hampshire
county: merrimack
city: Salisbury
address: Jct. of NH 127 and US 4
gers_id: 8482e250-4708-421f-8b1d-e9486701f607
overture_version: 2
status: finished
lon: -71.714976
lat: 43.38021725
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000235
sculpt: sculpt.py
anchor:
  lon: -71.714976
  lat: 43.38021725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d11a5bdc1ed51c0e8be9cd9aeb0454060915f3fc4ed51c089eaad81adb04540c6a4bf97c2ed51c033a31f0da7b0454003250516c0ed51c062f3716da8b045409d11a5bdc1ed51c0e8be9cd9aeb04540
  bbox:
  - -71.715103
  - 43.380098
  - -71.714849
  - 43.380336
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000235 — Salisbury Academy Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Salisbury Academy Hall: 2.5-story white clapboard 40x30ft ground, upper floors overhang east gable end 10ft on plain posts, 3 doors under overhang with 4-light transoms, medium gable roof boxed cornice returns tar-paper shingles, brick chimney offset toward west gable, large 4-pane double sash, 35ft 1-story shed from NE corner. Photo 1 viewed (side+east overhang).

## Match decision

Identity: assumptive identity_held. Nearest 8482e250 17.0m score23, rectangle 13.4x23.4m = academy (15.2m incl overhang) merged with 35ft shed inline; junction of NH127/US4. Assumptive identity_held (<=25m, size/form convergence, no name). REJECTED Salisbury Safety Complex/Church name-sim candidates 264/173m.
Chosen GERS `8482e250-4708-421f-8b1d-e9486701f607` v2, score 23.0, dist 17.0 m, area 304.8 m².
Anchor = footprint ring vertex-mean (-71.714976000, 43.380217250), never the NRHP point [-71.71468321699996, 43.38025724500005].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 21°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): main narrowed to documented 40x30 ft (12.2x9.1 m) inside merged footprint; upper overhang on 4 plain posts with under-overhang open and 3 transomed doors visible; shed cut to partial-width NE-corner block beyond overhang.

Heights eave 7.0 m / total 10.0 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 75000235 Salisbury Academy Building
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 2/3/3/4/2 = 2.80
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Cut shed to a partial-width NE-corner block and leave under-overhang open (doors/posts visible); narrow main depth toward documented 30 ft (9.1 m).
footprintProblem: merged
Documented 40x30 ft hall, upper floor overhanging east gable 10 ft on posts with 3 doors beneath, 35 ft 1-storey shed from NE corner only.
Model main is 13.4 m wide (vs 9.1 m depth) and shed is a full-width 8.2 m continuation filling the space under the overhang, burying the 3 doors and posts in a solid block (render confirms).
Side window rhythm and offset west chimney are plausible; white clapboard/tar-paper roof correct.
Assumptive match 17 m, no name; 13.4x23.4 m merged rectangle does not converge on documented dimensions, so identity/footprint remain unproven.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Shed is short of the documented 35 ft and protrudes past the east wall; west gable end is blank.
footprintProblem: merged
Main block now at documented 40x30 ft inside the merged footprint, upper floors overhang the east gable on four plain posts, and the under-overhang is open with three transomed doors visible.
Shed is cut to a partial-width NE-corner block and side window rhythm stays regular. Improvement from prior 2.80, no regression; identity remains assumptive but size/form now converge.
