---
nrhp_ref: '82000330'
name: Nampa Presbyterian Church
state: idaho
county: canyon
city: Nampa
address: 2nd St. and 15th Ave., S.
gers_id: bbe45130-d7e9-4523-9e58-42a4e73aa316
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.55808675
lat: 43.57586725
eave_height_m: 7.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000330
sculpt: sculpt.py
anchor:
  lon: -116.55808675
  lat: 43.57586725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009ca6cf0eb8235dc058e4d70fb1c9454003081f4ab4235dc0f60b76c3b6c94540b4024356b7235dc023f433f5bac9454065e3c116bb235dc05648f949b5c945409ca6cf0eb8235dc058e4d70fb1c94540
  bbox:
  - -116.558294
  - 43.575716
  - -116.557879
  - 43.576018
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000330 — Nampa Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Gothic Revival rock-faced random-coursed stone, 60ft frontage, two-story profile half basement + tall auditorium, tall parapeted gables doubled stepped corner buttresses front/sides, minimally T plan outset front foyer/stair ell, pair Tudor-arched doorways stone hoods separated/flanked short buttresses slit lights, large Gothic window recessed lateral stone bank rectangular lights below stained tracery, side full-length Gothic window, tripled louvered lancet windows above stained glass both streets, smooth stone coping, hanging cross/sign present congregation. Photo view from west.

## Match decision

point-in rectangle score90 area550m2 26.8x20.6m fits church + rear cast-stone block; front NW per photo caption.
Anchor = footprint ring vertex-mean (-116.558086750, 43.575867250), never the NRHP point
(-116.55796466699996, 43.57587085200004). Overture 2026-12-16.0, GERS bbe45130-d7e9-4523-9e58-42a4e73aa316 v2,
score 90.0, dist 0.0m, area 549.8m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -134deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.8 m / total 11.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.54, 0.5, 0.45, 1], roof [0.3, 0.28, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture stone.
Gaps: rear smaller block merged in rectangle; tracery simplified to plain Gothic glazing. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 3.5/4.0/3.5/4.0/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Gothic windows are stepped glazing blocks without tracery and the doubled stepped corner buttresses are weak
footprintProblem: none
