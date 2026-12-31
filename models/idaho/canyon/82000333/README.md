---
nrhp_ref: '82000333'
name: St. Paul's Rectory and Sisters' House
state: idaho
county: canyon
city: Nampa
address: 810 15th Ave., S.
gers_id: 2b240042-798a-4c8c-a6d3-efea269c7940
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: medium-high
lon: -116.5634635
lat: 43.570976
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000333
sculpt: sculpt.py
anchor:
  lon: -116.5634635
  lat: 43.570976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000adf6b0170a245dc0986da7ad11c94540c2340c1f11245dc07bd976da1ac94540d95c35cf11245dc0cf6740bd19c945405c55f65d11245dc029b3412619c945408b8ba37213245dc0245e9ece15c94540dc12b9e00c245dc0e7a6cd380dc94540adf6b0170a245dc0986da7ad11c94540
  bbox:
  - -116.563687
  - 43.570716
  - -116.563116
  - 43.571132
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000333 — St. Paul's Rectory and Sisters' House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

originally simple 33x45ft rectangle two stories stucco front-facing gable double-level bungalow pitch, rectangular addition right side matching, connector left rear to church north, facade three narrow bays flanking single 6-over-1 sash each level, central entrance steps raked parapets outset gabled porch solid walls Tudor-arch opening multi-pane door sidelights, above porch small square nine-light, round-arched segmented keystoned attic light, rear kitchen/sleeping porches. Photo view from northwest.

## Match decision

point-in merged complex strip score90 area898m2 46m long; documented 10x13.7m rectory inset near NRHP point v3..17, remainder demoted. Front NW.
Anchor = footprint ring vertex-mean (-116.563463500, 43.570976000), never the NRHP point
(-116.56345035699997, 43.57084949600005). Overture 2026-12-16.0, GERS 2b240042-798a-4c8c-a6d3-efea269c7940 v2,
score 90.0, dist 0.0m, area 898.2m2.
footprintProblem: too-big. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -132deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.4 m / total 9.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.80, 0.72, 0.54, 1], roof [0.4, 0.32, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: exact position along merged strip inferred from point; addition/connector demoted. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Demoted merged-complex slabs shrunk/lowered to 12x7 m and 12x11 m, 1.35 m high, flanking but no longer dominating the 10x13.7 m rectory. footprintProblem: too-big. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.0/3.5/3.5/4.0/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Demoted merged-complex slabs flank the 10x13.7 m rectory and dominate its setting in the outline
footprintProblem: too-big

Final scores: 3.5/3.5/3.5/3.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Demoted slabs still flank and front the rectory in plan and stucco reads mustard-brown rather than light
footprintProblem: too-big
