---
nrhp_ref: 02000391
name: Cheyenne County Courthouse
state: kansas
county: cheyenne
city: St. Francis
address: 212 E. Washington St.
gers_id: 0dfec9ca-ce5c-40af-9c1b-3cf1e2a263aa
overture_version: 3
status: finished
held_reason: null
lon: -101.79955858
lat: 39.7745281
eave_height_m: 12.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000391
sculpt: sculpt.py
anchor:
  lon: -101.79955858
  lat: 39.7745281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000092d332ad287359c0e6a617c627e343403c33c1702e7359c07b38dca227e34340a157f2672e7359c07ce8274124e34340067c235f2e7359c0d79bbdd820e34340d803f74d2b7359c037d208ec20e343405c1c959b287359c0d7c9cffc20e3434092d332ad287359c0e6a617c627e34340
  bbox:
  - -101.7997095
  - 39.7744399
  - -101.7993535
  - 39.7746513
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 51cdd608-4c7e-4f34-97d0-eb1f9e9a299d
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000391 — Cheyenne County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1924-25 Classical Revival four-story (ground/first/second + parapet-screened third-floor jail) buff-brick courthouse, 100x84 ft stated, rectangular, flat roof, dressed limestone foundation/belt course/sills/cornice/parapet balustrade, nine bays N/S and five E/W, paired/tripartite sash windows, south projecting pavilion with six quarter-engaged Tuscan columns on pedestals, plain entablature inscribed Cheyenne County, three semicircular-arched doors with keystones, grand stair with torcheres, limestone clock encasement (timepiece removed) on parapet. Photos 1-3 viewed (south entrance/exterior).

## Match decision

score 115.0 point-in-footprint, name-sim 1.00, dist 0.0m, area 693.8m2, margin 98.8 over 48.4m2 neighbour; 30.5x23.4m footprint converges with stated 100x84ft. Identity confident.
Anchor = primary footprint ring vertex-mean (-101.79955858, 39.77452810),
never the NRHP point [-101.79957819499998, 39.77460072800005].

## Model / stages / palette / heights

1. Massing rooted in footprint axes (u=east, v=north), explicit dimensions in sculpt.py.
2. Openings/features per Section 7/photos as above.
3. Refinement: bands/cornices/columns/marquee/crosses/steps as documented; lettering not modelled.

Heights eave 12.2 m / total 13.0 m. Palette wall [0.72, 0.6, 0.45, 1],
roof [0.45, 0.45, 0.46, 1], accent [0.25, 0.28, 0.32, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 02000391 Cheyenne County Courthouse (independent judge, did not sculpt)

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Paired/tripartite sash are reduced to single wide window units and the parapet-screened jail floor reads as a blank mass, so the upper facade rhythm is coarser than the nomination/photos.
footprintProblem: none

Evidence checked: Section 7 text and Photos 1-2 in cache-ks1-4; candidate.gltf render (pipeline/render_gltf_png.py). Wall colour is carried by texture, so the renderer's tan default is not scored against the buff-brick palette.
Critique: Massing/roof 4 — rectangular flat-roof block at stated 100x84 ft scale, south pavilion, parapet/cornice and clock encasement present. Openings/bays 4 — nine bays N/S and five E/W over three window levels plus three arched south doors, regular rhythm, but sash pairing lost. Features 4 — six Tuscan columns on pedestals, entablature/inscription band, grand stair and torcheres; lettering not modelled. Materials/color 4 — buff brick with limestone trim bands. Footprint fit 5 — point-in-footprint, name match, 30.5x23.4 m converges with stated dimensions.
Regression/detail check: Windows regular, no overlapping/irregular complexity; silhouette detail is a clock encasement (not a spire/statue), correctly placed on the south parapet; no invented chimneys/dormers/signage.
