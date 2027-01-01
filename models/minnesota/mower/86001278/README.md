---
nrhp_ref: '86001278'
name: Booth Post No. 130--Grand Army of the Republic Hall
state: minnesota
county: mower
city: Grand Meadow
address: S. Main St. between First and Second Sts.
gers_id: 5d328c91-83ae-4380-8bd0-e4bc493f8b8d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.5729665
lat: 43.7043058625
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001278
sculpt: sculpt.py
anchor:
  lon: -92.5729665
  lat: 43.7043058625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003de30c0fab2457c02d3f709527da4540e3a8dc44ad2457c051b92ea127da454095c67949ad2457c0a5619dcf25da4540206e3df9aa2457c0ed2708c325da4540c04efbf7aa2457c0f2e43f4926da45407f1a52a0aa2457c034a6bb4626da45408b3b399eaa2457c0227d491927da45409d024f10ab2457c0e0bbcd1b27da45403de30c0fab2457c02d3f709527da4540
  bbox:
  - -92.5730766
  - 43.7042774
  - -92.5729137
  - 43.7043344
publishable: false
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001278 — Booth Post No. 130--Grand Army of the Republic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1891 GAR hall, simple frame clapboard, front-facing steep gable, projecting gabled front portico diamond shingles/Eastlake columns (later enclosed, storm door), cant front corners with scroll brackets and windows, diamond-shingle frieze band, sill course over vertical sheathing, 1/1 boarded windows, asphalt roof, concrete-block foundation, brick chimney. Photo viewed.

## Match decision

Named candidate score41.9 dist15.4m area74m2 name-sim0.69, margin26.7; cant-corner outline matches. Identity confident.
Chosen GERS `5d328c91-83ae-4380-8bd0-e4bc493f8b8d` v2, score 41.9, dist 15.4 m, area 74.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.5729665, 43.7043058625), never the NRHP point [-92.57298989899994, 43.704139342000076].
Frame 6.14×13.05 m at 269.16°, front at +v, centre offset (0.04, -2.29).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 3.8 m / total 7.6 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.25, 0.24, 0.23, 1], accent [0.4, 0.3, 0.22, 1], texture wood.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86001278 Booth Post No. 130--Grand Army of the Republic Hall

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: cant front corners with scroll brackets/windows — a signature of the hall and its outline — are modelled as square corners
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: simple clapboard frame hall, steep front gable, projecting gabled enclosed portico with diamond shingles/Eastlake columns, cant corners, diamond-shingle frieze, boarded 1/1 windows, brick chimney. Model has steep gable, portico, side windows, band, chimney and white clapboard and is recognisable, but cant corners are absent, frieze band is a plain brown strip rather than diamond shingles, and portico door/window detail is simplified.

Regression/detail check: Side windows regular; silhouette steep gable/portico/chimney correct. Detail check: diamond shingles and cant-corner brackets missing, no spurious dormers.
