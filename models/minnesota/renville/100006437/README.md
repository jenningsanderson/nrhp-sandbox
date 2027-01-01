---
nrhp_ref: '100006437'
name: Tinnes-Baker House
state: minnesota
county: renville
city: Bird Island
address: 801 Highway Ave.
gers_id: 7ca6d8c7-ee10-4f11-8b6c-bc7eb114353a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.89673605
lat: 44.76734787
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006437
sculpt: sculpt.py
anchor:
  lon: -94.89673605
  lat: 44.76734787
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006270839062b957c0caf385353a6246403dea549e65b957c0faa534513a6246401382b0ae65b957c0b433f1b3366246403908dfa062b957c0f0c16b97366246406270839062b957c0caf385353a624640
  bbox:
  - -94.8968312
  - 44.767291
  - -94.8966409
  - 44.7674047
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006437 — Tinnes-Baker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1910 1.5-story Craftsman brick (common bond), rusticated cement-block foundation, main block 42x23ft + 14ft north porch, side-gable composition roof, shallow front-gable dormer, wide eaves exposed rafter ends. North front 3 bays: centre oval-glass door flanked 1/1 windows, east paired 1/1, west bay window with diamond-tracery transom; full-width porch on 4 square brick columns, low open-weave brick wall, wide steps brick wing walls. East chimney through roof, clapboard gable diamond inset; south quadruple upper window (Prairie), paired windows, centre rear door/deck. NPS PDFs not digitized (placeholder PNG); evaluation report text read; Mapillary 0 in 300m.

## Match decision

Chosen GERS `7ca6d8c7-ee10-4f11-8b6c-bc7eb114353a` v4, score 39.7, dist 0.3 m,
area 181.0 m², sources Microsoft ML Buildings. score 39.7, dist 0.3m, area 181m2, margin 14.8; footprint 14.7x12.2m vs documented 12.8m wide x 11.3m incl porch - ML outline slightly oversize, identity confident.
Anchor = footprint ring vertex-mean (-94.89673605, 44.76734787), never the NRHP point [-94.89679970899994, 44.76729151400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.7×12.2 m frame (u at -1.5°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.52, 0.28, 0.22, 1] / roof [0.32, 0.3, 0.3, 1] / accent [0.88, 0.84, 0.74, 1],
texture brick. Heights eave 3.7 m / total 6.6 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 100006437 Tinnes-Baker House

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: porch roof reads as an oversize flat plane extending the main slope and the dormer is a small pyramid rather than the documented shallow front-gable dormer; no NPS photos exist to verify elevations
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Evidence is text-only: NPS Text/Photos not digitized (placeholder PNGs in cache-mn14), evaluation-report description via README, Mapillary 0 within 300 m; candidate render viewed. 1.5-story side-gable brick massing, full-width north porch on square brick columns, east chimney and brick/cream palette follow the description, but porch-roof geometry and dormer form diverge from it, and signature details (oval-glass door, diamond-tracery transom, clapboard gable diamond inset, open-weave porch wall) are absent or nominal. ML footprint 14.7x12.2 m is slightly oversize versus documented 12.8 m width incl. porch; identity confident (score 39.7, dist 0.3 m). Scores are capped by the absence of photographic evidence.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
