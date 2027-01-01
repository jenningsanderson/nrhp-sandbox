---
nrhp_ref: '80004540'
name: Osbeck, Ernst, House
state: minnesota
county: lincoln
city: Lake Benton
address: 106 S. Fremont St.
gers_id: a755f9f4-870f-4c3a-b18f-61694f71066f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 30.9/9.1m shallow ML footprint'
lon: -96.28634605
lat: 44.260019
eave_height_m: 6.1
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004540
sculpt: sculpt.py
anchor:
  lon: -96.28634605
  lat: 44.260019
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000286f360c551258c028976b76492146407568a219551258c070abc54c47214640359c8df0511258c088bf812447214640e8a221e3511258c040ab274e49214640286f360c551258c028976b7649214640
  bbox:
  - -96.2864441
  - 44.2599836
  - -96.286248
  - 44.2600544
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 30.9/9.1m shallow ML footprint'
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004540 — Osbeck, Ernst, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1896-97 two-story Queen Anne, irregular plan, multi-gable roof, octagonal corner tower patterned shingles+finial, two-thirds front porch turned posts incised spandrels, horizontal/vertical wood bands, two first-floor bay windows pent roofs, front gable heavy bargeboards scroll fretwork patterned shingles. Photos front/tower/porch viewed (garage/privy not modelled).

## Match decision

Chosen GERS `a755f9f4-870f-4c3a-b18f-61694f71066f` v4, score 30.9, dist 9.1 m,
area 113.2 m², sources Microsoft ML Buildings. score 30.9, dist 9.1m nearest, area 113m2, margin 9.3; assumptive nearest <=25m on Fremont St, identity_held. Footprint shallow rectangle vs irregular plan - tower/porch/bays modelled within/against it, orientation inferred.
Anchor = footprint ring vertex-mean (-96.28634605, 44.260019), never the NRHP point [-96.28642698999994, 44.25990649800008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×7.3 m frame (u at -2.0°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.92, 0.89, 0.82, 1] / roof [0.3, 0.28, 0.28, 1] / accent [0.45, 0.38, 0.3, 1],
texture clapboard. Heights eave 6.1 m / total 9.4 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 80004540 Osbeck, Ernst, House

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 3/2/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: shallow rectangular ML footprint (15.4x7.3 m) cannot carry the irregular Queen Anne plan; tower/porch/bays are squeezed against a plain box and openings are sparse/irregular versus the photos
footprintProblem: wrong-shape

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (front, tower, porch) in cache-mn14; candidate render viewed. Multi-gable roof, octagonal corner tower with finial, two-thirds porch and bay pent roofs are attempted and the white clapboard/dark roof palette is right, but the render reads as a plain shallow box: tower is small and pushed to a rear corner, porch is barely legible, heavy bargeboards/scroll fretwork/patterned shingles are absent, and window placement does not reproduce the documented bay rhythm. Match is assumptive nearest (score 30.9) with orientation inferred from the long axis; footprint shape contradicts the irregular plan.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
