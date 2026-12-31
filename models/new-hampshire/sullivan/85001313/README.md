---
nrhp_ref: 85001313
name: Garber House
state: new-hampshire
county: sullivan
city: Goshen
address: Willey Hill Rd.
gers_id: 620a4ba1-175d-4956-9d7d-520a073ed785
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-3): merged footprint/assumptive identity
  remains; nominated-size model sits inside rather than fills merged outline, footprint
  fit 2 (JUDGE)'
lon: -72.1321625
lat: 43.278697550000004
eave_height_m: 3.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001313
sculpt: sculpt.py
anchor:
  lon: -72.1321625
  lat: 43.278697550000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000012e6ddd720852c04d70a076aea3454075c2f0b6770852c059d6a2aaaea34540c3bb5cc4770852c03d258c0baca345400b8b9b64750852c0ccb161f2aba34540b287516b750852c03221e692aaa34540f5238ff1720852c02ceee478aaa34540012e6ddd720852c04d70a076aea34540
  bbox:
  - -72.13231
  - 43.2786399
  - -72.1320108
  - 43.2787679
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (sullivan-3): merged footprint/assumptive
    identity remains; nominated-size model sits inside rather than fills merged outline,
    footprint fit 2 (JUDGE)'
  sculptor_agent: 9b3750e9-3eaf-4aa3-ab87-44aadf73783f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001313 — Garber House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1835 1.5-story plank farmhouse, granite foundation, gable; main 32x20ft 5x2 bays 6/6 sash, Federal central entry fluted surrounds/corner blocks/diamond panel/4-pane sidelights; ell+connected garage 42x15ft west set back 7ft with open porch bracketed posts, garage 4-pane transom; barn SE separate. Photo: dark clapboard main right, white entry, porch+garage left, light roof.

## Match decision

Chosen 620a4ba1 267.1m2 dist21.4 score18.6 nearest <=25m assumptive identity_held: L-outline 24.0m long = main+ell/garage (74ft=22.6m), east block deeper/front south, west ell front recessed with porch notch as nominated; area >> nomination ~118m2 (merged rear/barn-side mass), model main+ell only within outline, depths enlarged to footprint. Chosen GERS `620a4ba1-175d-4956-9d7d-520a073ed785` v2, score 18.6, dist 21.4 m, area 267.1 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.1321625, 43.278697550000004), never the NRHP point (-72.13176400199995, 43.27883494000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at -1.6°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): depths cut to nomination inside merged outline (main 9.1→6.1 m = 20 ft, ell/garage 6.7→4.6 m = 15 ft; fronts/porch notch kept, merged rear mass not modelled, footprint fit remains merged/held); Federal entry rebuilt with pilasters, header, diamond panel and sidelights; rear windows split regular per block, chimney moved onto reduced ridge.

Heights eave 3.4 m / total 7.0 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.
6. Fix (stage-6, re-judge HELD 3.20): main block shortened 38→32 ft nominated length (9.75 m), ell+garage extended to 42 ft nominated (12.8 m), Federal entry/chimney re-centred, chimney now brick (wall material) instead of white trim. Merged footprint/assumptive identity remains held.

## Judge reviews

# Judge review — 85001313 Garber House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Reduce block depths to nomination (main 32x20 ft, ell/garage 42x15 ft); modelled depths fill a merged outline far larger than the house.
footprintProblem: merged

Main 5-bay block with central Federal entry, west ell/garage set back with open bracketed porch and light roof follow photo.
Garage opening and porch posts present; entry surround reduced to a box, fluted/diamond detail absent.
Depths enlarged to footprint distort the farmhouse proportions; dark wall/light roof palette correct.
Outline area >> nomination; merged rear mass makes footprint fit poor.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged footprint/assumptive identity remains; main length is ~38 ft vs nominated 32 ft and chimney renders white trim, not brick.
footprintProblem: merged
Independent re-judge: nomination depths (20 ft main, 15 ft ell/garage), Federal pilasters/header/diamond/sidelights and regular rear windows are real improvements, no window-regularity regression vs stage 3.
Porch/garage and dark-wall/light-roof read correctly, but the model now sits inside, rather than fills, the merged outline, so footprint fit stays below the pass bar.
Mean improves 2.80 -> 3.20; held on footprint fit.

## Re-judge after stage 6
Re-judge scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged footprint/assumptive identity remains; nominated-size model sits inside, rather than fills, the merged outline.
footprintProblem: merged
Independent re-judge: candidate==stage-6 verified; main shortened to nominated 32 ft, ell+garage extended to nominated 42 ft, entry/chimney re-centred, chimney now brick-toned not white trim.
Federal entry, porch/garage and regular front/rear windows retained with no regularity regression vs stage 3. Mean improves 3.20->3.40; held on footprint fit 2.
