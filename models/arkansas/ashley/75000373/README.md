---
nrhp_ref: '75000373'
name: Watson-Sawyer House
state: arkansas
county: ashley
city: Hamburg
address: 502 E. Parker St.
gers_id: 29ff3357-2ef9-41a3-9ef1-9c8545b06d58
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.79337141
lat: 33.22370326
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000373
sculpt: sculpt.py
anchor:
  lon: -91.79337141
  lat: 33.22370326
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cadc216ac7f256c05b69087d9f9c40401e9f35e4c4f256c0e41e01929f9c4040ddf4c2f8c4f256c09f5912a0a69c404088d68a36c7f256c0d4e29d8da69c4040655ccc2ac7f256c08f1436a8a29c4040be03f2dbc6f256c04e53baaaa29c4040e266a7d5c6f256c007ad2c76a09c4040537b116dc7f256c01feffa71a09c4040cadc216ac7f256c05b69087d9f9c4040
  bbox:
  - -91.793422
  - 33.2236172
  - -91.7932673
  - 33.223835
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000373 — Watson-Sawyer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity_held (assumptive nearest, small margin). No judge scores claimed; awaiting independent judge.

## Evidence

1870 two-storey wooden (oak) rectilinear house, gable roof, eclectic provincial style; symmetrical facade with centered two-storey portico on fluted Doric-capital columns, ribbon woodwork in portico and gable pediments, pairs of shuttered windows flanking portico on both floors, exterior-end chimneys at each gable end, double-paneled entry doors on both floors with sidelights/multi-light transom, wide frieze with paired brackets/drop pendants; 1949 one-storey rear addition. Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `29ff3357-2ef9-41a3-9ef1-9c8545b06d58` v4, score 32.2, dist 7.8 m,
area 295.3 m², sources Microsoft ML Buildings.
nearest candidate, dist 7.8 m, score 32.2, margin only 4.8 over 397.2 m2 neighbour at 12.6 m, area 295.3 m2; outline main block + north rear addition fits. Assumptive nearest: identity_held.
Anchor = footprint ring vertex-mean (-91.79337141, 33.22370326), never the NRHP point
(-91.79348790599994, 33.22369697900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 6.8 m / total 9.4 m from nomination form and
photo proportion. Palette wall [0.92, 0.9, 0.84, 1], roof [0.32, 0.32, 0.34, 1], accent [0.25, 0.3, 0.36, 1],
texture clapboard. Gaps/inference: Ribbon woodwork/shutters simplified; portico pediment simplified; wall colour assumed white/cream (B&W photos).

## Judge reviews

# Judge — 75000373 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: two-storey portico pediment/ribbon woodwork and paired shuttered windows are simplified; portico reads as columns with a small pyramid cap rather than a pedimented portico
footprintProblem: none

Two-storey gabled block, rear one-storey addition, centred portico columns/decks, double doors both floors, paired flanking windows and exterior-end chimneys match Section 7/photo; white/cream clapboard is assumed from B&W photos. Identity is assumptive with small margin, footprint outline fits main+rear addition. Regression/detail: symmetrical regular fenestration, chimneys correct at gable ends, no dormers/signage; frieze brackets/pendants and shutters weak.
