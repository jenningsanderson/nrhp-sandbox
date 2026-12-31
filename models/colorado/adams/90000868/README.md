---
nrhp_ref: 90000868
name: Harris Park School
state: colorado
county: adams
city: Westminster
address: 7200 Lowell Blvd.
gers_id: 6e75cd86-9664-4c07-9db7-b8c98a5d26bf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.033967275
lat: 39.827629025
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000868
sculpt: sculpt.py
anchor:
  lon: -105.033967275
  lat: 39.827629025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f49a68a12e425ac0231521d0f4e9434059edabbc2e425ac0acd50dcaeae94340555689682a425ac07c235faeeae94340bb63b14d2a425ac0892249b5f4e94340f49a68a12e425ac0231521d0f4e94340
  bbox:
  - -105.0341026
  - 39.8274744
  - -105.033832
  - 39.8277836
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000868 — Harris Park School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (south/east + tower detail))

One-story school, truncated hip asphalt-shingle roof, square plan, tan fired brick over original red sandstone brick. Original square south tower/entrance with tapered roof and finial, tall narrow windows; entrance gables with half-timbering suggestion above arched doorways, fanlights over semicircular arches, nine-over-nine sash with red-brick lintels/sills, one tan-brick chimney near centre.

## Match decision

Point-in score 90.0, no rival within 270 m.
Chosen GERS `6e75cd86-9664-4c07-9db7-b8c98a5d26bf` v2, score 90.0, dist 0.0 m,
area 768 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.669081687927246.
Anchor = footprint ring vertex-mean (-105.033967275, 39.827629025), never the NRHP point [-105.03384157999994, 39.82768863000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.8×22.6 m block (u at 89.1°, front W), one-story truncated-hip block + south tower.
2. Openings/features: arched entries, tall 9/9 sash rows.
3. Refinement: entrance gable, chimney, red trim band.

Heights eave 4.2 m / total 7.8 m — Eave 4.2m/total 7.8m tower; Overture height 4.67m corroborates.
Gaps/inference: 1926 addition merged in one footprint; internal division not modelled. Mapillary not used.

## Judge reviews

# Independent judge — adams/90000868

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/5 = 3.40
Verdict: HELD
Largest discrepancy: Square south entrance tower squat without tapered roof/finial legibility; 9/9 sash rows sparse and half-timbered entrance gables coarse.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
