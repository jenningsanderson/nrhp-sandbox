---
nrhp_ref: 15000130
name: Hill, Joseph and Ann, Cabin
state: utah
county: davis
city: Layton
address: 2133 W. 1000 South
gers_id: 0a4b7543-757b-4c80-9487-9327c0f85cf3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -112.00516845
lat: 41.0451324
eave_height_m: 2.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000130
anchor:
  lon: -112.00516845
  lat: 41.0451324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001649601855005cc0f98b344cc88544402ed0494a55005cc04d1afe2ec7854440b183efa254005cc0ca3be2ebc6854440b1c80ad954005cc0481b47acc58544408dad0c4f54005cc0faf3c87ac5854440ab819ce653005cc0ff06edd5c78544401649601855005cc0f98b344cc8854440
  bbox:
  - -112.0052057
  - 41.0450891
  - -112.0051209
  - 41.0451751
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000130 — Hill, Joseph and Ann, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1851-58 1-story single-pen log cabin 19x15.5 ft, longer sides E/W, round logs double saddle notch, concrete pad, wood-shingle gable roof wider overhang, interior brick chimney east of ridge near north end, openings west door+window (originally faced west), north window, east door, south none, 6/6 windows wood surrounds; SE corner of parcel, backyard of 2000 house, gazebo west, outhouse south. Photos in Text PDF viewed (west + SW elevations).

## Match decision

Top candidates rejected: 388 m2 = 2000 house, 296 m2 neighbor. 3rd candidate 37 m2 at 61.8 m NE chosen by size convergence (documented ~27 m2 cabin) + SE-backyard position; identity_held for distance. Chosen GERS 0a4b7543-757b-4c80-9487-9327c0f85cf3, score 0.0, dist 61.8 m,
area 37.0 m2, sources ['Esri Community Maps'], name None.
Anchor = footprint ring vertex-mean (-112.00516845, 41.0451324), never the NRHP
point [-112.00575999999995, 41.04506500000008]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: clapboard wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 2.6 m, total 4.1 m. Eave 2.6/ridge 4.0 m, documented 5.8x4.7 m cabin, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000130.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000130.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000130


- Overture 2026-12-16.0 footprint 0a4b7543-757b-4c80-9487-9327c0f85cf3 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

minor regression/material pass only (shingle-vs-log contrast, west wood surrounds). COULD NOT FIX largest discrepancy: footprint identity unproven (61.8 m) and FOOTPRINTS must stay unchanged in this round — needs parcel/aerial verification and possible re-rooting by parent.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 15000130 Hill, Joseph and Ann, Cabin

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 4/5
- Materials/color: 4/5
- Footprint fit: 2/5

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Footprint identity unproven: chosen 37 m2 trace is 61.8 m from NRHP point, despite strong log-cabin model.
footprintProblem: unsure-match
Fix instructions: Verify cabin location/footprint against parcel/aerial evidence; if trace is wrong, re-root model on correct footprint without changing documented form.
Regression check: Openings match documented west/north/east pattern; log courses regular; no floating features; gable roof correct; no porch/overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: footprint identity unproven: chosen 37 m2 trace is 61.8 m from NRHP point.
footprintProblem: unsure-match
Regression check: log courses, west door/window and chimney legible, no floating features; door glazing triangular in render.
Justification: Model itself is strong, but footprint fit fails the >=3 gate and cache does not prove identity; HELD.
