---
nrhp_ref: '75000386'
name: County Line School and Lodge
state: arkansas
county: fulton
city: Gepp
address: NW of Gepp on E side of Baxter-Fulton county line, 2 mi. S of state line
gers_id: c32295ea-d6ba-467e-a6b7-ee019a0ccdc4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.15020515
lat: 36.48689258
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000386
sculpt: sculpt.py
anchor:
  lon: -92.15020515
  lat: 36.48689258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f237eb9d9b0957c081d14087543e4240615a8a9a9e0957c06a8f728b543e42408bd9379c9e0957c0775d09ee513e42403f73d6a79c0957c0235faeea513e424009d341a89c0957c02a503008513e42401cb7989f9b0957c000d18206513e4240f237eb9d9b0957c081d14087543e4240
  bbox:
  - -92.1503058
  - 36.4868477
  - -92.1501231
  - 36.4869551
publishable: false
footprint_problem: too-big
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
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000386 — County Line School and Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1879 two-storey frame school/lodge, rectangular approx 40x25ft, white clapboard, shingle gable roof (ridge lowered ~4ft in 1972 rebuild), pediment-suggestive trim over openings, double-door entry with concrete porch (c.1920), three window openings along east and west elevations first floor, six-light double-hung sash second floor, 14in sill cover over cast stone foundation fill c.1920, brick flue/chimney NW interior corner c.1920. Text PDF; Photos PDF not digitized.

## Match decision

Chosen GERS `c32295ea-d6ba-467e-a6b7-ee019a0ccdc4` v4, score 27.9, dist 12.1 m,
area 160.9 m², sources Microsoft ML Buildings. only candidate, score 27.9 dist 12.1m area 160.9m2 L-outline larger than documented 93m2 rectangle (ML/porch merge likely); isolated rural building, assumptive identity_held, model kept inside footprint at documented proportions scaled to footprint.
Anchor = footprint ring vertex-mean (-92.15020515, 36.48689258), never the NRHP point
(-92.15023766199994, 36.48706408500004).

## Model / stages / palette / heights

1. Massing: footprint 15.5×10.5 m, model documented 12.2×7.6 m within it on footprint axes (u at 0°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 3.0, footprint too-big): massing shrunk within 15.5x10.5 m / 160.9 m2 footprint to documented approx. 40x25 ft = 12.2x7.6 m rectangle; pediment-suggestive lintel trim added over side openings; footprint oversize/identity_held documented, not modelled. Awaiting separate re-judge.

Eave 6.4m/total 8.6m two storeys + lowered gable ridge; ML height 4.1m disregarded. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 75000386 County Line School and Lodge

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint/model at 15.5x10.5 m (160.9 m2 L-outline) is far larger than the documented approx. 40x25 ft (12.2x7.6 m, ~93 m2) rectangle, inflating every elevation.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text, Photos PDF not digitized. Two-storey white clapboard frame block, shingle gable, concrete entry porch/steps, three side windows per floor, front/rear upper pairs, foundation band and NW brick chimney match description in kind. Pediment-suggestive opening trim absent; second-floor side count follows first floor rather than documented six-light sash detail. Sole candidate, identity assumptive. Regression/detail: regular windows, single chimney, no dormers/signage; scale, not detail, is the failure.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Model now matches documented approx. 40x25 ft plan, but chosen sole-candidate footprint remains 15.5x10.5 m/160.9 m2 L-outline vs documented ~93 m2 rectangle, so footprint identity/scale are unverified (footprint <3 fails pass bar despite mean).
footprintProblem: too-big

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered; massing shrunk within footprint to 12.2x7.6 m, pediment-suggestive lintel trim added over side openings. Three side windows/floor, white clapboard, shingle gable, concrete porch, foundation band and single NW brick chimney retained; no dormers/signage or other complexity added.
