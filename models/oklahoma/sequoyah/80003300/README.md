---
nrhp_ref: '80003300'
name: Citizen's State Bank
state: oklahoma
county: sequoyah
city: Marble City
address: Seminole and Main Sts.
gers_id: 92194aa1-414f-48dc-8008-3408c1300a56
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.8321824
lat: 35.58041545
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003300
sculpt: sculpt.py
anchor:
  lon: -94.8321824
  lat: 35.58041545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000068041bd73fb557c074b279c14cca414024e93f1045b557c0975a4af14cca4140dd22d51c45b557c06325e65949ca4140213eb0e33fb557c0407d152a49ca414068041bd73fb557c074b279c14cca4140
  bbox:
  - -94.8323433
  - 35.5803578
  - -94.8320215
  - 35.5804731
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003300 — Citizen's State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1902 two-story rectangular stone bank, 25ft east front x 60ft south side, random ashlar limestone east/south, red-brick shared north wall, coursed rubble rear, limestone water table, corbelled stone cornices between floors and at top, diagonal SE main entrance porch supported by single Doric limestone column carrying second-story corner, east front double window below/two single above, south side five windows up/four down + rear door, flat roof. Photos 1-2 viewed (SE front, rear/SW).

## Match decision

Chosen GERS `92194aa1-414f-48dc-8008-3408c1300a56` v1, score 39.0, dist 1.0 m,
area 349.9 m², sources OpenStreetMap. score39.0 dist1.0m margin22.5; footprint 28.9x12.1m/350m2 vs bank 18.3x7.6m/139m2 = merged with adjacent building north of shared wall; bank modelled dominant SE portion, north strip subordinated plain brick, footprintProblem merged.
Anchor = footprint ring vertex-mean (-94.83218240, 35.58041545), never the NRHP point
(-94.83225435599996, 35.58035251300004).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 7.0 m / total 7.7 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.74, 0.68, 0.56, 1] ROOF [0.4, 0.38, 0.36, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture ashlar. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 80003300 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged footprint: 28.9x12.1m/350m2 vs bank 25x60ft/139m2
footprintProblem: merged

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Two-story stone bank, flat roof, diagonal SE entrance with column and south window rhythm present; north strip subordinated as plain brick but still inflates massing. Corbelled cornices/water table weak. Regression/detail: windows regular; corner entrance is correct identity feature.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Bank proper only now modelled; merged 350m2 footprint vs 139m2 bank root mismatch remains.
