---
nrhp_ref: '83003237'
name: Allen, Judge J. W. F., House
state: west-virginia
county: hardy
city: Moorefield
address: South Fork Rd.
gers_id: 971030e2-4b17-4326-a780-17d0f1c9d88f
overture_version: 4
status: finished
held_reason: null
lon: -78.96140464
lat: 39.05693842
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003237
anchor:
  lon: -78.96140464
  lat: 39.05693842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009ca5643989bd53c0b693d27d4a87434019822dc088bd53c023e06b63478743401b1b704c85bd53c0b73de6a848874340d3de3bc585bd53c0b63176c24b8743409ca5643989bd53c0b693d27d4a874340
  bbox:
  - -78.9615005
  - 39.0568661
  - -78.9612609
  - 39.0569995
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003237 — Allen, Judge J. W. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: 1842 Ingleside Greek Revival, low-pitch hip roof, four brick chimneys at corners (2 dummy), brick dentils under eaves, rose brick painted white, 8ft 6/6 windows green shutters, one-bay temple porch, transom/sidelights diamond pattern, 1960s two-story rear addition. Footprint 201m2 rectangle; stories inferred 2 from photo/form (text truncated) labelled inference.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/83003237-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 201.3m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: story count inferred.
Anchor = footprint ring vertex-mean (-78.96140464, 39.05693842), never the NRHP point [-78.96134602499995, 39.05691639400004].
Footprint 201.3 m2, dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.2 m, total 9.4 m. 2 stories tall 8ft windows + low hip.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 83003237 Allen, Judge J. W. F., House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Low-pitch hip, four corner chimneys, one-bay temple porch, tall 8ft windows and white-painted brick all read; rectangular footprint fits.

Final scores: 4/4/4/3.5/4 = 3.90
Verdict: PASS
Largest discrepancy: story count inferred (text truncated) and 1960s rear addition not differentiated; dentils/shutters simplified to green window panels
footprintProblem: none
