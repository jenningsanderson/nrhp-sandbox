---
nrhp_ref: '84003046'
name: M.K. and T. Depot in Laverne
state: oklahoma
county: harper
city: Laverne
address: Main St.
gers_id: 04b76677-a1e6-4c38-9712-a52b4d63d28c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held size-convergence at 27.4 m
lon: -99.89117778
lat: 36.71007405
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003046
sculpt: sculpt.py
anchor:
  lon: -99.89117778
  lat: 36.71007405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d8f58e608f958c0b92ddb98e85a4240b3caf1af0af958c095cdc1d8e75a4240de66e03609f958c0474fdbd0de5a42406dcbdb6c07f958c06aaff490df5a42400d8f58e608f958c0b92ddb98e85a4240
  bbox:
  - -99.8912773
  - 36.7099248
  - -99.8910782
  - 36.7102233
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held size-convergence at 27.4 m
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003046 — M.K. and T. Depot in Laverne

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1912 one-story MKT depot 35x100 ft, vertical/horizontal wood siding Stick style, millwork brackets, slate-tile hipped roof wide eaves, bay projection with king-post gable ticket window east, paired 2x3 sash, panelled doors with transoms, plank freight doors, U-shaped freight dock north, two interior brick chimneys, LAVERNE roof sign south; white paint charcoal trim; photos confirm long hip roof, bracketed eaves, dock.

## Match decision

Chosen GERS `04b76677-a1e6-4c38-9712-a52b4d63d28c` v2, score 12.6, dist 27.4 m,
area 317.1 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest 27.4 m score 12.6 BUT footprint 31.5x10.1 m = nomination 100x35 ft almost exactly, long axis depot form north of Main St; size convergence reassignment; identity_held.
Anchor = footprint ring vertex-mean (-99.89117778, 36.71007405), never the NRHP point
(-99.89150995499995, 36.70994175800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.5×10.1 m block (centre offset 0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.9 m / total 6.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): LAVERNE roof sign, Stick brackets, bay ticket window. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 84003046 M.K. and T. Depot in Laverne
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity by size convergence only (score 12.6, 27.4m, identity_held) though 31.5x10.1m matches 35x100ft; LAVERNE roof sign absent and Stick brackets/bay ticket window weak
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long one-story depot with wide-eave hipped slate roof, bay projection, chimneys, freight dock and paired sash matches photos in form. White/charcoal palette suggested.
Regression/detail check: Sash regular paired, chimneys present, no spurious dormers/spire; signage blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: identity by size convergence only (score 12.6, 27.4m, identity_held) though 31.5x10.1m matches 35x100ft; LAVERNE roof sign absent and Stick brackets/bay ticket window weak
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (LAVERNE roof sign, Stick brackets, bay ticket window). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
