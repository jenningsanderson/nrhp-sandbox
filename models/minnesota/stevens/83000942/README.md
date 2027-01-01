---
nrhp_ref: '83000942'
name: Alberta Teachers House
state: minnesota
county: stevens
city: Alberta
address: Main St.
gers_id: 5f921b5a-af58-431e-9032-0f17eeb858a8
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned after rejecting adjacent school footprint'
lon: -96.04830632
lat: 45.57591558
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000942
sculpt: sculpt.py
anchor:
  lon: -96.04830632
  lat: 45.57591558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d1a7fa3a150358c09be84e0bb9c9464082a21e47180358c0a7203f1bb9c946400b410e4a180358c054b252f7b7c946407c3e6fcf180358c013f1d6f9b7c94640c41be3d4180358c0df8728cbb5c946406c83c943150358c0a9d08ab9b5c94640d1a7fa3a150358c09be84e0bb9c94640
  bbox:
  - -96.0483906
  - 45.5758583
  - -96.0481708
  - 45.5759615
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned after rejecting adjacent
    school footprint'
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000942 — Alberta Teachers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 Alberta Teachers House, 2.5-story rectangular frame building on high foundation, gable roof facing street, modest Craftsman detailing exposed rafter ends, brackets, varied surfaces shingle/clapboard/stucco, double-hung windows singly and in groups, front projecting window bay and open gable-roofed porch with Craftsman detailing, large dormers on both north and south sides, adjacent to Alberta Public School.

## Match decision

Chosen GERS `5f921b5a-af58-431e-9032-0f17eeb858a8` v1, score 27.1, dist 12.9 m,
area 182.0 m², sources OpenStreetMap.
REJECTED top candidate 04ab9f03 (score 30.0, dist 10m, 2971m2 = adjacent school building, wrong size/identity per nomination adjacency). Chosen 5f921b5a score 27.1, dist 12.9m, area 182.0m2 house-sized footprint; nearest defensible <=25m assumptive (identity_held).
Anchor = footprint ring vertex-mean (-96.04830632, 45.57591558), never the NRHP point
(-96.04808426699998, 45.575760280000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.4 m / total 10.0 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — stevens 83000942 Alberta Teachers House

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 3.5/2.5/2.5/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: large north/south dormers are misshapen and front projecting window bay, grouped windows and Craftsman brackets/rafter ends are weak
footprintProblem: unsure-match

Critique: Massing/roof: 2.5-story rectangular frame block, street-facing gable, high foundation and open porch read well against the photo. Openings/bays: double-hung rhythm is present but sparse, front bay and grouped windows are missing, basement windows absent. Features: porch and dormers present in outline; exposed rafter ends, brackets, varied shingle/clapboard/stucco surfaces and chimney do not read. Materials/color: light frame palette plausible, surface variation lost. Footprint: rejecting the 2971 m2 adjacent school candidate was correct; chosen 182 m2 house footprint at 12.9 m is defensible but assumptive, identity held.
Regression/detail: dormer complexity is misshapen rather than evidence-led; windows mostly regular; no spire/statue/signage; chimney should be checked against photo.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
