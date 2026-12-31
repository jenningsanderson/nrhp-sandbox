---
nrhp_ref: 83001141
name: Hills House
state: new-hampshire
county: hillsborough
city: Hudson
address: 211 Derry Rd.
gers_id: b7185aa8-cf5c-40b1-9f82-f444a00d459f
overture_version: 4
status: held
lon: -71.43412034545455
lat: 42.796386445454544
eave_height_m: 6.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001141
sculpt: sculpt.py
anchor:
  lon: -71.43412034545455
  lat: 42.796386445454544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000009f573cf5c8db51c090190346f26545407b08f4d3c9db51c0256310b3f26545406f1283c0cadb51c0cd29b7a3ee654540224d614ac9db51c07a4501eced654540699d02aac9db51c00ad80e46ec65454076960ff7c7db51c05ec2fc70eb654540d6cff643c7db51c0b6b9d683ee6545406bee8dc6c6db51c01aa721aaf0654540b76e9406c8db51c03dd92846f165454058dc24abc7db51c0b950f9d7f2654540043752b6c8db51c06c0fd65af36545409f573cf5c8db51c090190346f2654540
  bbox:
  - -71.43425
  - 42.7962476
  - -71.4340073
  - 42.7964891
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-4): assumptive unnamed ML footprint
  score 27.3 dist 12.7m, identity unconfirmed, footprint fit 3 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-4): assumptive unnamed
    ML footprint score 27.3 dist 12.7m, identity unconfirmed, footprint fit 3 (JUDGE
    stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001141 — Hills House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Large 2-story Shingle Style frame, high-pitched roof, porches/towers/bays/gables; principal NW elevation full-width porch, clapboard 1st story, engaged cylindrical NE tower conical slate roof, shingled 2nd story banks of 3 sash, half-timbered stage dated 1890, SW 3-sided bay under gable, eyebrow dormer, large brick chimney; NE porte-cochere Palladian window hip roof; 1-story south wing semicircular bay fieldstone chimney. Photo: dark shingled gabled house, conical tower left, white 1-story wing right.

## Match decision

Chosen GERS `b7185aa8-cf5c-40b1-9f82-f444a00d459f` v4, score 27.3, dist 12.7 m,
area 298 m², sources Microsoft ML Buildings. score 27.3, dist 12.7m, 298m2 complex plan; next candidate Alvirne High School 275.9m rejected.
Identity: assumptive identity_held: nearest <=25m, size/complex-plan convergence, unnamed ML footprint.
Anchor = footprint ring vertex-mean (-71.43412034545455, 42.796386445454544), never the NRHP point
(-71.43422572699995, 42.79616215400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 71°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.00, largest: tower hidden, porch sparse, materials undifferentiated): cylindrical tower enlarged (r2.45) and brought forward to principal elevation, full-width porch extended with deck/7 columns/rail, tower sash tiers, white south wing + clapboard first-story band vs shingled upper (total 13.2 m). Footprint identity remains assumptive/held.

Heights eave 6.8 m / total 12.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001141 Hills House
Judge agent: separate judge
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Verify assumptive footprint and enlarge/forward cylindrical conical tower and full-width porch on principal elevation.
footprintProblem: unsure-match
Main gable, south wing, porte-cochere and conical tower present, but tower hides behind roof in render vs photo.
Banks of sash coded, yet principal porch/bay rhythm reads sparse; Palladian window approximated.
Porch columns/rail, eyebrow dormer, chimneys and SW bay present.
Dark shingle palette partly correct; clapboard first story/white wing not differentiated. Nearest-footprint assumptive match, unnamed ML, identity held.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Verify assumptive footprint; principal porch/tower now present but identity and shingle/clapboard balance remain unconfirmed.
footprintProblem: unsure-match
Improvement vs prior 3.00: cylindrical conical tower enlarged (r2.45) and brought forward with regular sash tiers, full-width porch extended with 7 columns/rail, white south wing and clapboard first-story band differentiated.
Regression check vs stage 3: no irregular-window complexity; tower enlargement is evidence-based, though the white first-story band may overstate the clapboard/shingle split.
Nearest-footprint assumptive match caps footprint fit at 3; mean below bar, HELD.
