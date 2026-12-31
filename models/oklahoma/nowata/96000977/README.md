---
nrhp_ref: '96000977'
name: Diamond Point Dependent District No. 44 School
state: oklahoma
county: nowata
city: Nowata
address: Jct. of Co. Rds. 409 and 24.5
gers_id: 24b94084-dc68-4641-bbe6-00023c2eadd5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.72036048
lat: 36.66316713
eave_height_m: 3.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000977
sculpt: sculpt.py
anchor:
  lon: -95.72036048
  lat: 36.66316713
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe41c9891bee57c03875d487e4544240575c1c951bee57c0a50925dde05442404628113c19ee57c0da92b0cae054424023ae523019ee57c0d93e8974e4544240fe41c9891bee57c03875d487e4544240
  bbox:
  - -95.7204335
  - 36.6631101
  - -95.7202874
  - 36.6632242
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000977 — Diamond Point Dependent District No. 44 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919 one-room red-brick school, native stone foundation, cross-gabled asphalt roof, brick east/west gables, two-story hipped-roof bell tower on west elevation (louvered enclosure), gable-roofed entry porch on south facade on two brick columns, south facade primary entrance + five 6/6 windows (outer singles, three interior ribbon) with semicircular window above ribbon, rear six paired 6/6 windows, east elevation no windows, brick chimney east, extended eaves. Photos 1-4 viewed.

## Match decision

Chosen GERS `24b94084-dc68-4641-bbe6-00023c2eadd5` v4, score 36.4, dist 3.6 m,
area 158.3 m², sources Microsoft ML Buildings. score 36.4 dist3.6m margin12.5; 12.8x12.4m square footprint fits one-room school + tower/porch within.
Anchor = footprint ring vertex-mean (-95.72036048, 36.66316713), never the NRHP point
(-95.72024847199998, 36.663146416000075).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 3.6 m / total 8.0 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.27, 0.2, 1] ROOF [0.32, 0.3, 0.29, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture brick. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 96000977 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: two-story hipped-roof bell tower on west elevation is mangled/illegible in roof massing
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

One-room brick school, cross-gable and south ribbon windows/porch posts present, square footprint fits. Bell tower + semicircular window + brick porch columns do not read; roof planes collide. Regression/detail: ribbon windows regular; chimney present; tower silhouette is the defect.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Cross-gable school reads, but two-story hipped bell tower still mangled in roof massing.
