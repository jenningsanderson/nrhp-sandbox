---
nrhp_ref: '88001377'
name: Roberta School Campus
state: oklahoma
county: bryan
city: Durant
address: Off OK E70
gers_id: 331ee824-4634-4dc4-9960-9577a33c2ceb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.30395505
lat: 33.92760612
eave_height_m: 4.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001377
sculpt: sculpt.py
anchor:
  lon: -96.30395505
  lat: 33.92760612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003dbf83fa711358c0a4367172bff6404088c0ecf9751358c0452e3883bff64040e1da3f05761358c0e39a4c26b8f6404096d9d605721358c0aee3ae14b8f640403dbf83fa711358c0a4367172bff64040
  bbox:
  - -96.3040784
  - 33.9274927
  - -96.3038317
  - 33.9277195
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001377 — Roberta School Campus

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Roberta School Campus two buildings: classroom 66x42 ft wood frame clapboard hipped roof gable dormer over archway recessed doors, windows to eaves; gymnasium/auditorium 80 ft south 74x66 ft wood clapboard sheet-metal gabled roof, small windows by twos to eaves, recessed front doors through archway, south end opened for vehicles. Point-in footprint is gym-sized; model gymnasium, classroom not modelled; photos show both white frame buildings.

## Match decision

Chosen GERS `331ee824-4634-4dc4-9960-9577a33c2ceb` v4, score 90.0, dist 0.0 m,
area 560.0 m², sources Microsoft ML Buildings.
point-in-footprint score 90.0 area 560 m2 22.5x24.9 m approx gym 22.6x20.1 m; campus complex, classroom second building not modelled.
Anchor = footprint ring vertex-mean (-96.30395505, 33.92760612), never the NRHP point
(-96.30395802699996, 33.92761637700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5×24.9 m block (centre offset 0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.4 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): gym gable emphasis, archway recessed doors, windows to eaves; classroom absent flagged. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 88001377 Roberta School Campus
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: campus complex: only gymnasium modelled, classroom building 80ft north absent; gym sheet-metal gabled roof renders hipped and archway recessed doors/windows to eaves sparse
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): White clapboard gym mass approx footprint size point-in, but small paired windows and vehicle opening do not read. Incompleteness keeps held.
Regression/detail check: Windows regular sparse, no spurious dormer/chimney on gym; classroom dormer/archway missing with building.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: campus complex: only gymnasium modelled, classroom building 80ft north absent; gym sheet-metal gabled roof renders hipped and archway recessed doors/windows to eaves sparse
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (gym gable emphasis, archway recessed doors, windows to eaves; classroom absent flagged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
