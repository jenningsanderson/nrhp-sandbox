---
nrhp_ref: 82001669
name: Union Church
state: new-hampshire
county: carroll
city: South Wolfeboro
address: S. Main St.
gers_id: bf1bbcb6-581f-4072-b2dc-c683681e3c7b
overture_version: 4
status: held
lon: -71.1766621
lat: 43.56298915
eave_height_m: 6.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001669.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001669.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001669
sculpt: sculpt.py
anchor:
  lon: -71.1766621
  lat: 43.56298915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ccc930934dcb51c0c1ec54af11c84540e9d907b44fcb51c098874cf910c84540dd2eea494fcb51c0f9533e5f0ec84540c11e13294dcb51c022b946150fc84540ccc930934dcb51c0c1ec54af11c84540
  bbox:
  - -71.1767397
  - 43.5629386
  - -71.1765845
  - 43.5630397
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-1): assumptive nearest footprint too
  small (96.6m2) for documented 35ft-square auditorium + 8ft porch; model honestly
  exceeds ML extent (JUDGE)'
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-1): assumptive nearest footprint
    too small (96.6m2) for documented 35ft-square auditorium + 8ft porch; model honestly
    exceeds ML extent (JUDGE)'
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001669 — Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: assumptive identity_held; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular clapboard gable church, split granite foundation, gable facade to road, recessed 8ft porch screened by 2 square Doric columns+antae, doors at recess ends, 3 second-story 6/6 facade windows, projecting cornice/pediment, pilaster corner boards; low 3-stage tower near front ridge: square stage, octagonal belfry elliptical-arch openings, dome/spire/fish weathervane; sides 3 large 16/12 windows, small modern south rear wing. Photo facade porch, tower/belfry/dome, side wing.

## Match decision

Chosen bf1bbcb6 v4 score28.9 dist11.1m area96.6 nearest <=25m on S. Main St, 10.7x9.0m (smaller than 35ft-square auditorium+porch, ML extent). Rejected 5a4fff0f north and 21d2f153 east larger fragments/neighbours, ce7d9bc6 south. Nearest+road convergence, assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.1766621, 43.56298915), never the NRHP point
(-71.17685572299996, 43.56307292900004). Identity: assumptive identity_held.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -77°, U -4.369999999999999..4.369999999999999, V -5.2299999999999995..5.2299999999999995), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 6.5 m, total 10.0 m
   (tower/cupola may exceed total where noted in sculpt.py).

5. Fix round (stage-5, judge HELD 3.20): model enlarged to nomination size -- 35 ft (10.67 m) square auditorium plus 8 ft recessed porch (13.11 m deep) centred on the anchor, honestly extending beyond the too-small 96.6 m2 ML footprint (footprint identity/size problem is in the source extent, not fixable by shrinking the documented building). Belfry rebuilt octagonal (8 segments) with elliptical-arch openings on four faces and a stacked-cone dome with fish weathervane, replacing cylinder+plain cone. Porch antae added beside the square Doric columns. Regression/detail: 3 facade windows and 3 tall side windows kept regular at the new scale.

## Judge reviews

# Judge review — 82001669 Union Church
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Enlarge footprint/model to 35ft-square auditorium plus recessed porch; dome the belfry
footprintProblem: too-small
Gable facade, recessed porch columns, 3 second-story windows, tall side windows and 3-stage tower match photo.
Belfry is cylinder+cone, not octagonal with elliptical arches and dome/fish vane.
Footprint 96.6m2 is smaller than documented auditorium+porch — too-small ML extent.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: ML footprint too small for documented 35ft auditorium + 8ft porch
footprintProblem: too-small
Model enlarged to nomination size with recessed porch, antae, octagonal belfry with elliptical arches, dome and fish weathervane replacing cylinder+cone.
Facade/side window rhythm regular at new scale; mean passes but footprint fit remains below bar as the model honestly exceeds the too-small extent. Improvement +0.40 over prior 3.20; HELD on footprint.
