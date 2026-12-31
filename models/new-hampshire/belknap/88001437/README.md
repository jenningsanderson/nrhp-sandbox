---
nrhp_ref: 88001437
name: Gordon--Nash Library
state: new-hampshire
county: belknap
city: New Hampton
address: Main St.
gers_id: 0f34fd01-ce6c-490a-9fc0-762a662ec8f4
overture_version: 4
status: finished
held_reason: null
lon: -71.65187895
lat: 43.60530925
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001437
sculpt: sculpt.py
anchor:
  lon: -71.65187895
  lat: 43.60530925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000534abec8bae951c0450a0a2879cd454044087e0ab6e951c0c85eeffe78cd4540614f3bfcb5e951c01aadfe637ccd454071917bbabae951c09758198d7ccd4540534abec8bae951c0450a0a2879cd4540
  bbox:
  - -71.6520254
  - 43.605255
  - -71.6517325
  - 43.6053635
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001437 — Gordon--Nash Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: assumptive match identity_held: nearest <=25m, form/position convergence only; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

Renaissance Revival gold-brick library (1895) south side Main St: 1 story over high basement (2 at rear), hip-roof main block parallel street, shallow wide entry pavilion centre north facade (semicircular arched entry, sandstone arch/pilasters, 1895 frieze, tall 1/1+stained-transom side windows), east north facade 3 tall windows, west 3 high single-pane, 3-bay ends, sandstone watertable/entablature + copper cornice, slate hips, wide gold chimney on south slope, 1962+1977 flat-roof 2-story rear additions covering rear facade. Photo 1 (north front) viewed.

## Match decision

ASSUMPTIVE identity_held: nearest candidate 12.2m, score27.8, 267.0m2 23.6x12.0m E-W rectangle immediately south of NRHP point/Main St - width, axis and south-of-Main position converge; unnamed ML footprint, no name convergence, flagged. Larger candidates W/S rejected as wrong scale/position for street-front block.
Chosen GERS `0f34fd01-ce6c-490a-9fc0-762a662ec8f4` v4, score 27.8, dist 12.2 m, area 267.0 m².
Anchor = footprint ring vertex-mean (-71.651878950, 43.605309250), never the NRHP point (-71.65200733599994, 43.60547340800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 180°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.
5. Fix (stage-5, judge 3.40 HELD): original hip block deepened (5.3->7.2 m) and entry pavilion deepened within footprint, rear additions correspondingly shallower; sandstone entablature/watertable, copper cornice, 1895 frieze band and regular dentils added, chimney on deepened south slope. Assumptive unnamed footprint south of Main St remains unverified/identity held -- geometry cannot confirm it. Regression check: east tall/west high window rhythm retained.

Heights eave 7.0 m / total 9.6 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88001437 Gordon--Nash Library
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Deepen original hip block/entry pavilion and verify assumptive unnamed footprint south of Main St.
footprintProblem: unsure-match
Hip main block, shallow entry pavilion and flat rear additions follow footprint rectangle and photo.
East three tall, west three high and pavilion arched entry windows match Section 7 rhythm.
Gold brick, sandstone bands and chimney present; 1895 frieze/copper cornice detail minimal.
Nearest unnamed outline converges by width/axis/position only; identity held, footprint 3.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Verify assumptive unnamed footprint south of Main St; copper cornice uses slate-roof color.
footprintProblem: unsure-match
Deepened hip block/entry pavilion within the footprint, shallower rear additions, sandstone entablature/watertable, frieze band, regular dentils and pilasters improve massing/detail; east tall/west high window rhythm retained. Identity remains unverified assumptive, capping footprint fit at 3. Improvement from prior mean 3.40.
