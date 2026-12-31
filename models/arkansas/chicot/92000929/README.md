---
nrhp_ref: '92000929'
name: Anderson, Dr. A. G., House
state: arkansas
county: chicot
city: Eudora
address: Jct. of Duncan and Main Sts.
gers_id: fe0b33d0-ee04-4689-b21e-ab17858be8f8
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: merged L footprint'
lon: -91.26164938
lat: 33.10925247
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000929
sculpt: sculpt.py
anchor:
  lon: -91.26164938
  lat: 33.10925247
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e564e256c1d056c077eee2a2ff8d4040387a466cc1d056c0f783cb74f98d40403fcd2445bfd056c06fced25ff98d40402d90453fbfd056c06ef6ac10fb8d40408871edfabbd056c0eb45a3f1fa8d404011f9d3ebbbd056c06b88e06eff8d4040e564e256c1d056c077eee2a2ff8d4040
  bbox:
  - -91.2618056
  - 33.1091728
  - -91.2614698
  - 33.1093639
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: merged L footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000929 — Anderson, Dr. A. G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
Board-and-batten cypress/pine frame house on brick piers, cross-gable roof reconstructed with sawn wood shingles (formerly corrugated tin over hand-split shakes), T-plan, full-facade west porch with dropped shed roof on six box columns, front door flanked by 6/6 double-hung windows, three decorative interior brick chimneys (one per room), north elevation three 6/6 windows incl. gable center, east single-leaf entrance near south corner of T gable end.

## Match decision

Chosen score 39.9, dist 0.1m, area 537.3m2 merged L footprint extending east into neighbour; modelled documented house in west strip (14m wide x 12.3m deep). identity_held: merged footprint.
Chosen GERS `fe0b33d0-ee04-4689-b21e-ab17858be8f8` v2, candidate score 39.9,
dist 0.1 m from its source record point, area 537.3 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.26164938, 33.10925247), never the NRHP point [-91.26147149499997, 33.109265367000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 14×12.3 m
   on footprint axes (u at 90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.3 m from nomination form and
story count. Wall [0.76, 0.7, 0.6, 1], roof [0.42, 0.36, 0.28, 1], accent [0.3, 0.28, 0.25, 1],
texture board. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 92000929 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/92000929-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: merged L-shaped footprint: the house is placed in an inferred west strip, so footprint fit/placement cannot be verified from the outline alone
footprintProblem: merged

## Critique

T-plan cross-gable form, full-facade west porch on six box columns under a dropped shed roof, central door flanked by 6/6 windows, north three-window rhythm with gable window, east entrance and three interior brick chimneys all follow Section 7. Board-and-batten/wood-shingle palette is plausible though brick piers and chimneys are not materially distinct. Main and cross sections overlap as full rectangles, blurring the T plan.

## Regression / detail check

Window regularity: regular 6/6 rhythm. Silhouette: three chimneys correct in count; one chimney/window panel reads detached in render, check placement. No invented dormer/signage.
