---
nrhp_ref: '78000883'
name: St. James Episcopal Church
state: colorado
county: rio-blanco
city: Meeker
address: 368 4th St.
gers_id: 0fc021e1-1338-48ff-94be-22df54b28c78
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.91075912307693
lat: 40.0385622
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000883
sculpt: sculpt.py
anchor:
  lon: -107.91075912307693
  lat: 40.0385622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000c935aa7848fa5ac05bc4c1eff004444099ae714749fa5ac0fbcff5d8f1044440c3a04ca349fa5ac0f4d83b48f404444062d7f6764bfa5ac054573ecbf304444045eff9064bfa5ac0aef02e17f10444402d4e6b894bfa5ac00856d5cbef0444407442e8a04bfa5ac0d905836bee04444039e51b1b4bfa5ac099a66329ed044440c88b964d4afa5ac0d44e8358ec0444406941de6149fa5ac09992f650ec0444408e90268348fa5ac0da39cd02ed0444407cc9101148fa5ac08cde043aee0444401d93c5fd47fa5ac07468eca6ef044440c935aa7848fa5ac05bc4c1eff0044440
  bbox:
  - -107.910866
  - 40.0384618
  - -107.910644
  - 40.0387049
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000883 — St. James Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint, tower position approximate. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Rectangular stone church gable roof, tower NW corner (wood shingles, bell 1889, double wooden door main entrance at tower base), one-story stone narthex small gable white cut shingles, lancet windows; main gable dominates front; regular rectangular windows stone sills, vestibule secondary entrance gable; east apse/chancel brick addition two small lancets; south three regular windows; buttresses, arched doors/windows. Parish hall separate not modelled.

## Match decision

Chosen GERS `0fc021e1-1338-48ff-94be-22df54b28c78` v2, score 90.0, dist 0.0 m,
area 353.3 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score90 area353m2 irregular 19.4x26.7m merged church+hall/apse; 201m2 north candidate likely parish hall rejected as primary. Model church nave+tower inside footprint.
Anchor = footprint ring vertex-mean (-107.91075912307693, 40.0385622), never the NRHP point
(-107.91084535499999, 40.03866441000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×11.0 m block on footprint axes (u at 10°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 5.2 m / total 8.6 m from nomination form and photo proportion.
Wall [0.68, 0.6, 0.5, 1] roof [0.52, 0.44, 0.34, 1] accent [0.9, 0.87, 0.8, 1] texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 78000883 St. James Episcopal Church (rio-blanco, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/1.5/2/3.5/2.5 = 2.50
Verdict: HELD
Largest discrepancy: NW tower is a plain pyramid cap instead of open belfry/spire in photo, and lancet/regular windows, narthex and buttresses are almost absent; nave reads as a plain stone barn.
footprintProblem: merged

Footprint merged church+parish hall/apse. Stone palette plausible. Fix tower/belfry, openings, narthex/apse.
